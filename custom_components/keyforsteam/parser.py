"""JSON-LD and gamePageTrans parsing helpers for KeyForSteam."""

from __future__ import annotations

import json
import logging
import re
from datetime import datetime
from typing import Any

from .const import (
    PAYMENT_METHOD_CARD,
    PAYMENT_METHOD_LOWEST_FEES,
    PAYMENT_METHOD_PAYPAL,
)

_LOGGER = logging.getLogger(__name__)


def safe_float(value: Any, default: Any = 0.0) -> float:
    """Safely convert a value to float, handling None, string, etc."""
    if value is None:
        return default
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


class KeyforSteamParserMixin:
    """Mixin providing JSON-LD and gamePageTrans extraction and parsing."""

    product_id: Any
    product_name: Any
    allow_accounts: bool
    payment_method: str
    ignore_unrealistic_prices: bool
    currency: str

    def _extract_json_ld(self, html: Any) -> Any:
        """Extract JSON-LD Product schema from HTML."""
        pattern = r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>'
        matches = re.findall(pattern, html, re.DOTALL | re.IGNORECASE)

        for match in matches:
            try:
                match = match.strip()
                if not match:
                    continue
                data = json.loads(match)
                if isinstance(data, list):
                    for item in data:
                        if isinstance(item, dict) and item.get("@type") == "Product":
                            return item
                elif isinstance(data, dict):
                    if data.get("@type") == "Product":
                        return data
                    if "@graph" in data:
                        for item in data["@graph"]:
                            if (
                                isinstance(item, dict)
                                and item.get("@type") == "Product"
                            ):
                                return item
            except json.JSONDecodeError:
                continue

        return None

    def _parse_offers(self, product_data: Any, url: Any) -> Any:
        """Parse offers from Product JSON-LD schema."""
        offers_data = product_data.get("offers")
        if not isinstance(offers_data, dict):
            offers_data = {}

        result: dict[str, Any] = {
            "product_id": product_data.get("@id") or self.product_id,
            "name": product_data.get("name") or self.product_name,
            "image": product_data.get("image"),
            "product_url": url,
            "low_price": None,
            "high_price": None,
            "currency": "EUR",
            "offer_count": 0,
            "offers": [],
            "rating": None,
            "last_updated": datetime.now().isoformat(),
        }

        rating_data = product_data.get("aggregateRating")
        if isinstance(rating_data, dict):
            result["rating"] = {
                "value": rating_data.get("ratingValue"),
                "count": rating_data.get("count") or rating_data.get("ratingCount"),
            }

        if offers_data.get("@type") == "AggregateOffer":
            result["low_price"] = safe_float(offers_data.get("lowPrice"), None)
            result["high_price"] = safe_float(offers_data.get("highPrice"), None)
            result["currency"] = offers_data.get("priceCurrency", "EUR")
            result["offer_count"] = offers_data.get("offerCount", 0)

            individual_offers = offers_data.get("offers", [])
            for offer in individual_offers:
                if isinstance(offer, dict):
                    seller = offer.get("seller", {})
                    result["offers"].append(
                        {
                            "price": safe_float(offer.get("price")),
                            "currency": offer.get("priceCurrency", "EUR"),
                            "seller": (
                                seller.get("name")
                                if isinstance(seller, dict)
                                else str(seller)
                            ),
                            "availability": (
                                "InStock"
                                if "InStock" in str(offer.get("availability", ""))
                                else "Unknown"
                            ),
                        }
                    )

        result["offers"].sort(key=lambda x: x.get("price", float("inf")))

        return result

    def _extract_game_page_trans(self, html: Any) -> Any:
        """Extract gamePageTrans JSON from the page source."""
        try:
            match = re.search(r"var gamePageTrans\s*=\s*(\{.*?\});", html, re.DOTALL)
            if match:
                return json.loads(match.group(1))
        except Exception as e:
            _LOGGER.error("Error parsing gamePageTrans: %s", e)
        return None

    def _parse_game_page_trans(self, game_data: Any, url: Any) -> Any:
        """Parse offers from gamePageTrans JS object."""
        if not isinstance(game_data, dict):
            return None
        prices = game_data.get("prices")
        if not isinstance(prices, list):
            prices = []

        filtered_prices = []
        for p in prices:
            is_account = p.get("account", False)
            if not self.allow_accounts and is_account:
                continue

            price_val = safe_float(p.get("price"))
            if self.payment_method == PAYMENT_METHOD_CARD:
                price_val = safe_float(p.get("priceCard")) or safe_float(p.get("price"))
            elif self.payment_method == PAYMENT_METHOD_PAYPAL:
                price_val = safe_float(p.get("pricePaypal")) or safe_float(
                    p.get("price")
                )
            elif self.payment_method == PAYMENT_METHOD_LOWEST_FEES:
                price_fields = []
                if p.get("priceCard") is not None:
                    card_price = safe_float(p.get("priceCard"))
                    if card_price > 0:
                        price_fields.append(card_price)
                if p.get("pricePaypal") is not None:
                    paypal_price = safe_float(p.get("pricePaypal"))
                    if paypal_price > 0:
                        price_fields.append(paypal_price)

                if price_fields:
                    price_val = min(price_fields)
                else:
                    price_val = safe_float(p.get("price"))

            if price_val <= 0:
                continue
            entry = dict(p)
            entry["effective_price"] = price_val
            filtered_prices.append(entry)

        if not filtered_prices:
            return None

        filtered_prices.sort(key=lambda x: x["effective_price"])

        if self.ignore_unrealistic_prices:
            filtered_prices = [
                p for p in filtered_prices if p["effective_price"] >= 0.80
            ]
            if len(filtered_prices) >= 2:
                p1 = filtered_prices[0]["effective_price"]
                p2 = filtered_prices[1]["effective_price"]
                if (p2 - p1) / p2 >= 0.70:
                    filtered_prices.pop(0)

        if not filtered_prices:
            return None

        low_price = filtered_prices[0]["effective_price"]
        high_price = max(p.get("effective_price", 0.0) for p in filtered_prices)

        result: dict[str, Any] = {
            "product_id": self.product_id,
            "name": game_data.get("name") or self.product_name,
            "image": None,
            "product_url": url,
            "low_price": low_price,
            "high_price": high_price,
            "currency": self.currency.upper(),
            "offer_count": len(filtered_prices),
            "offers": [],
            "rating": None,
            "last_updated": datetime.now().isoformat(),
        }

        merchants = game_data.get("merchants")
        if not isinstance(merchants, dict):
            merchants = {}

        for p in filtered_prices:
            merchant_id = str(p.get("merchant"))
            merchant_info = merchants.get(merchant_id, {})
            result["offers"].append(
                {
                    "price": safe_float(p.get("effective_price")),
                    "currency": self.currency.upper(),
                    "seller": p.get("merchantName") or merchant_info.get("name"),
                    "availability": "InStock" if p.get("dispo") == 1 else "Unknown",
                    "is_account": p.get("account", False),
                }
            )

        result["offers"].sort(key=lambda x: x.get("price", float("inf")))
        return result

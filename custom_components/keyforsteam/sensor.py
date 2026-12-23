"""KeyForSteam sensor entities using AllKeyShop JSON-LD structured data."""

import logging
from typing import Any

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorStateClass,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceEntryType
from homeassistant.helpers.entity import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import DOMAIN
from .coordinator import (
    CLOUDFLARE_MARKERS,
    UPDATE_INTERVAL,
    USER_AGENTS,
    KeyforSteamDataUpdateCoordinator,
    _async_create_issue,
)
from .parser import safe_float

_LOGGER = logging.getLogger(__name__)

__all__ = [
    "CLOUDFLARE_MARKERS",
    "UPDATE_INTERVAL",
    "USER_AGENTS",
    "KeyforSteamBaseEntity",
    "KeyforSteamDataUpdateCoordinator",
    "KeyforSteamOfferCountSensor",
    "KeyforSteamPriceSensor",
    "KeyforSteamRatingSensor",
    "_async_create_issue",
    "async_setup_entry",
    "safe_float",
]


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    """Set up the KeyforSteam sensors from a config entry."""
    _LOGGER.debug("Setting up KeyforSteam sensors for entry: %s", entry.entry_id)

    coordinator = hass.data[DOMAIN][entry.entry_id]["coordinator"]

    entities = [
        KeyforSteamPriceSensor(coordinator, entry),
        KeyforSteamRatingSensor(coordinator, entry),
        KeyforSteamOfferCountSensor(coordinator, entry),
    ]
    async_add_entities(entities)


class KeyforSteamBaseEntity(SensorEntity):
    """Base class for KeyforSteam sensors."""

    _coordinator: KeyforSteamDataUpdateCoordinator

    def __init__(
        self, coordinator: KeyforSteamDataUpdateCoordinator, entry: ConfigEntry
    ):
        """Initialize the sensor."""
        self._coordinator = coordinator
        self._entry = entry
        self._attr_has_entity_name = True

    @property
    def available(self) -> Any:
        """Return if entity is available."""
        return self._coordinator.last_update_success

    @property
    def device_info(self) -> DeviceInfo:
        """Return device information for grouping sensors."""
        return DeviceInfo(
            identifiers={(DOMAIN, self._coordinator.product_id)},
            name=self._coordinator.product_name
            or f"Game {self._coordinator.product_id}",
            manufacturer="AllKeyShop",
            model="Game Price Tracker",
            entry_type=DeviceEntryType.SERVICE,
            configuration_url=(
                (self._coordinator.data or {}).get("product_url")
                if self._coordinator.data
                else None
            ),
        )

    async def async_added_to_hass(self) -> None:
        """Subscribe to updates."""
        self.async_on_remove(
            self._coordinator.async_add_listener(self.async_write_ha_state)
        )


class KeyforSteamPriceSensor(KeyforSteamBaseEntity):
    """Representation of a KeyforSteam price sensor."""

    _attr_device_class = SensorDeviceClass.MONETARY
    _attr_state_class = SensorStateClass.TOTAL
    _attr_icon = "mdi:gamepad-variant"
    _attr_translation_key = "lowest_price"

    def __init__(
        self, coordinator: KeyforSteamDataUpdateCoordinator, entry: ConfigEntry
    ):
        """Initialize the sensor."""
        super().__init__(coordinator, entry)
        self._attr_unique_id = f"keyforsteam_{coordinator.product_id}_price"

    @property
    def native_unit_of_measurement(self) -> Any:
        """Return the unit of measurement based on the currency."""
        if self._coordinator.data:
            currency = self._coordinator.data.get("currency", "EUR")
            return {"EUR": "€", "USD": "$", "GBP": "£"}.get(currency, currency)
        return "€"

    @property
    def native_value(self) -> Any:
        """Return the lowest price."""
        if self._coordinator.data:
            return self._coordinator.data.get("low_price")
        return None

    @property
    def extra_state_attributes(self) -> Any:
        """Return the state attributes."""
        if not self._coordinator.data:
            return {}

        data = self._coordinator.data
        attributes = {
            "product_name": data.get("name"),
            "product_id": data.get("product_id"),
            "product_url": data.get("product_url"),
            "low_price": data.get("low_price"),
            "high_price": data.get("high_price"),
            "currency": data.get("currency"),
            "offer_count": data.get("offer_count"),
            "last_updated": data.get("last_updated"),
        }

        rating = data.get("rating")
        if rating:
            attributes["rating"] = rating.get("value")
            attributes["rating_count"] = rating.get("count")

        offers = data.get("offers", [])
        if offers:
            best_offer = offers[0]
            attributes["best_seller"] = best_offer.get("seller")
            attributes["best_price"] = best_offer.get("price")

            top_offers = []
            for offer in offers[:5]:
                top_offers.append(f"{offer.get('seller')}: {offer.get('price')}€")
            attributes["top_offers"] = top_offers
            attributes["all_offers"] = offers[:10]

        return attributes


class KeyforSteamRatingSensor(KeyforSteamBaseEntity):
    """Representation of a KeyforSteam rating sensor."""

    _coordinator: KeyforSteamDataUpdateCoordinator
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_icon = "mdi:star"
    _attr_translation_key = "rating"
    _attr_entity_registry_enabled_default = False

    def __init__(
        self, coordinator: KeyforSteamDataUpdateCoordinator, entry: ConfigEntry
    ):
        """Initialize the sensor."""
        super().__init__(coordinator, entry)
        self._attr_unique_id = f"keyforsteam_{coordinator.product_id}_rating"

    @property
    def native_value(self) -> Any:
        """Return the rating."""
        if self._coordinator.data:
            rating_data = self._coordinator.data.get("rating")
            if rating_data:
                return rating_data.get("value")
        return None

    @property
    def extra_state_attributes(self) -> Any:
        """Return the state attributes."""
        if not self._coordinator.data:
            return {}

        rating_data = self._coordinator.data.get("rating")
        if rating_data:
            return {"rating_count": rating_data.get("count")}
        return {}


class KeyforSteamOfferCountSensor(KeyforSteamBaseEntity):
    """Representation of a KeyforSteam offer count sensor."""

    _coordinator: KeyforSteamDataUpdateCoordinator
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_icon = "mdi:store"
    _attr_translation_key = "offer_count"
    _attr_entity_registry_enabled_default = False

    def __init__(
        self, coordinator: KeyforSteamDataUpdateCoordinator, entry: ConfigEntry
    ):
        """Initialize the sensor."""
        super().__init__(coordinator, entry)
        self._attr_unique_id = f"keyforsteam_{coordinator.product_id}_offer_count"

    @property
    def native_value(self) -> Any:
        """Return the offer count."""
        if self._coordinator.data:
            return self._coordinator.data.get("offer_count")
        return None

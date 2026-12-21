from typing import Any

"""Binary sensor for KeyforSteam price alerts."""

import logging

from homeassistant.components.binary_sensor import BinarySensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceEntryType
from homeassistant.helpers.entity import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import (
    CONF_PRICE_ALERT_THRESHOLD,
    DEFAULT_PRICE_ALERT_THRESHOLD,
    DOMAIN,
)

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    """Set up KeyforSteam binary sensors from a config entry."""
    coordinator = hass.data[DOMAIN][entry.entry_id]["coordinator"]

    async_add_entities(
        [
            KeyforSteamStockBinarySensor(coordinator, entry),
            KeyforSteamPriceAlertSensor(coordinator, entry),
        ]
    )


class KeyforSteamBaseBinarySensor(BinarySensorEntity):
    """Base class for KeyforSteam binary sensors."""

    def __init__(self, coordinator: Any, entry: ConfigEntry) -> None:
        """Initialize the binary sensor."""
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


class KeyforSteamPriceAlertSensor(KeyforSteamBaseBinarySensor):
    """Binary sensor for price alerts."""

    _attr_icon = "mdi:tag-alert"
    _attr_translation_key = "price_alert"

    def __init__(self, coordinator: Any, entry: ConfigEntry) -> None:
        """Initialize the binary sensor."""
        super().__init__(coordinator, entry)
        self._attr_unique_id = f"keyforsteam_{coordinator.product_id}_price_alert"

    @property
    def _threshold(self) -> float:
        """Get current threshold from options."""
        return float(
            self._entry.options.get(
                CONF_PRICE_ALERT_THRESHOLD,
                self._entry.data.get(
                    CONF_PRICE_ALERT_THRESHOLD, DEFAULT_PRICE_ALERT_THRESHOLD
                ),
            )
        )

    @property
    def icon(self) -> str:
        """Return the icon to use in the frontend."""
        return "mdi:tag-alert" if self.is_on else "mdi:tag-outline"

    @property
    def is_on(self) -> Any:
        """Return True if price is below threshold."""
        if not self._coordinator.data:
            return False

        low_price = self._coordinator.data.get("low_price")
        if low_price is None or self._threshold <= 0:
            return False

        return float(low_price) <= self._threshold

    @property
    def extra_state_attributes(self) -> Any:
        """Return the state attributes."""
        threshold = self._threshold
        attributes = {"threshold": threshold}

        if self._coordinator.data:
            low_price = self._coordinator.data.get("low_price")
            attributes["current_price"] = low_price
            if low_price is not None and threshold > 0:
                attributes["price_difference"] = round(low_price - threshold, 2)

        return attributes


class KeyforSteamStockBinarySensor(KeyforSteamBaseBinarySensor):
    """Binary sensor for stock status."""

    _attr_icon = "mdi:package-variant"
    _attr_translation_key = "stock"

    def __init__(self, coordinator: Any, entry: ConfigEntry) -> None:
        """Initialize the binary sensor."""
        super().__init__(coordinator, entry)
        self._attr_unique_id = f"keyforsteam_{coordinator.product_id}_stock"

    @property
    def icon(self) -> str:
        """Return the icon to use in the frontend."""
        return "mdi:package-variant" if self.is_on else "mdi:package-variant-closed"

    @property
    def is_on(self) -> Any:
        """Return True if game is in stock."""
        if not self._coordinator.data:
            return False

        offer_count = self._coordinator.data.get("offer_count", 0)
        return offer_count > 0

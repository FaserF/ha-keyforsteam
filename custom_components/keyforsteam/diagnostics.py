"""Diagnostics for KeyforSteam integration."""

from typing import Any

from homeassistant.components.diagnostics import async_redact_data
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

from .const import DOMAIN

TO_REDACT = {
    "api_key",
    "token",
    "password",
    "secret",
    "email",
    "username",
    "cookie",
    "webhook_url",
    "webhook_secret",
    "title",
}
ISSUE_KEYS_TO_REDACT = {
    "api_key",
    "token",
    "password",
    "secret",
    "email",
    "username",
    "cookie",
}


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: ConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    coordinator = hass.data[DOMAIN][entry.entry_id]["coordinator"]

    diagnostics = {
        "entry": {
            "entry_id": entry.entry_id,
            "title": async_redact_data({"title": entry.title}, TO_REDACT)["title"],
            "data": async_redact_data(dict(entry.data), TO_REDACT),
            "options": async_redact_data(dict(entry.options), TO_REDACT),
        },
        "coordinator": {
            "product_id": coordinator.product_id,
            "product_name": coordinator.product_name,
            "product_slug": coordinator.product_slug,
            "currency": coordinator.currency,
            "consecutive_failures": coordinator.consecutive_failures,
            "last_successful_fetch": (
                coordinator.last_successful_fetch.isoformat()
                if coordinator.last_successful_fetch
                else None
            ),
            "api_repair_created": coordinator.api_repair_created,
            "not_found_repair_created": coordinator.not_found_repair_created,
            "last_update_success": coordinator.last_update_success,
        },
    }

    if coordinator.data:
        diagnostics["data"] = coordinator.data

    return diagnostics

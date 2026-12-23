"""Repair issue helpers for KeyForSteam coordinator."""

from __future__ import annotations

import inspect
from datetime import datetime
from typing import TYPE_CHECKING, Any

from homeassistant.core import HomeAssistant

from .const import (
    DOMAIN,
    ISSUE_TRACKER_URL,
    REPAIR_API_FAILURE,
    REPAIR_PRODUCT_NOT_FOUND,
    REPAIR_THRESHOLD_HOURS,
)

if TYPE_CHECKING:
    from homeassistant.config_entries import ConfigEntry


def _async_create_issue(
    hass: HomeAssistant,
    domain: str,
    issue_id: str,
    *,
    config_entry_id: str | None = None,
    **kwargs: Any,
) -> None:
    """Create a repair issue compatible with HA versions before and after 2026.12."""
    from homeassistant.helpers import issue_registry as ir

    if (
        config_entry_id is not None
        and "config_entry_id" in inspect.signature(ir.async_create_issue).parameters
    ):
        kwargs["config_entry_id"] = config_entry_id
    ir.async_create_issue(hass, domain, issue_id, **kwargs)


# Markers that indicate a Cloudflare/bot-detection page (applies to both
# non-200 responses AND to 200 responses that are challenge pages).


class KeyforSteamRepairsMixin:
    """Mixin handling API failure and 404 repair issues."""

    if TYPE_CHECKING:
        hass: HomeAssistant
        entry: ConfigEntry
        product_id: str
        product_name: str | None
        api_repair_created: bool
        not_found_repair_created: bool
        last_successful_fetch: datetime | None

    async def _handle_api_repair(self, failed: bool) -> None:
        """Handle calculation and creation/resolution of API failure repair."""
        from homeassistant.helpers import issue_registry as ir

        # Use global issue ID across all products so the issue is reported once instead of per entity
        issue_id = REPAIR_API_FAILURE

        if not failed:
            ir.async_delete_issue(self.hass, DOMAIN, issue_id)
            ir.async_delete_issue(
                self.hass, DOMAIN, f"{REPAIR_API_FAILURE}_{self.product_id}"
            )
            self.api_repair_created = False
            return

        if self.api_repair_created:
            return

        if self.last_successful_fetch is None:
            hours_since_success: float = float(REPAIR_THRESHOLD_HOURS + 1)
        else:
            hours_since_success = (
                datetime.now() - self.last_successful_fetch
            ).total_seconds() / 3600

        if hours_since_success >= REPAIR_THRESHOLD_HOURS:
            _async_create_issue(
                self.hass,
                DOMAIN,
                issue_id,
                config_entry_id=self.entry.entry_id,
                is_fixable=False,
                is_persistent=True,
                severity=ir.IssueSeverity.WARNING,
                translation_key=REPAIR_API_FAILURE,
                translation_placeholders={
                    "product_name": self.product_name or self.product_id,
                    "issue_url": ISSUE_TRACKER_URL,
                },
            )
            self.api_repair_created = True

    async def _handle_not_found_repair(self, is_404: bool) -> None:
        """Handle calculation and creation/resolution of 404 repair."""
        issue_id = f"{REPAIR_PRODUCT_NOT_FOUND}_{self.product_id}"

        if not is_404:
            from homeassistant.helpers import issue_registry as ir

            ir.async_delete_issue(self.hass, DOMAIN, issue_id)
            self.not_found_repair_created = False
            return

        if self.not_found_repair_created:
            return

        from homeassistant.helpers import issue_registry as ir

        _async_create_issue(
            self.hass,
            DOMAIN,
            issue_id,
            config_entry_id=self.entry.entry_id,
            is_fixable=False,
            is_persistent=True,
            severity=ir.IssueSeverity.ERROR,
            translation_key=REPAIR_PRODUCT_NOT_FOUND,
            translation_placeholders={
                "product_name": self.product_name or self.product_id,
                "issue_url": ISSUE_TRACKER_URL,
            },
        )
        self.not_found_repair_created = True

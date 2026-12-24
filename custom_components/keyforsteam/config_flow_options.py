"""Options flow for KeyforSteam integration."""

from typing import Any

try:
    import probatio as vol
except ImportError:
    import voluptuous as vol  # type: ignore[no-redef]
from homeassistant import config_entries
from homeassistant.helpers.selector import (
    BooleanSelector,
    BooleanSelectorConfig,
    NumberSelector,
    NumberSelectorConfig,
    NumberSelectorMode,
    SelectOptionDict,
    SelectSelector,
    SelectSelectorConfig,
    SelectSelectorMode,
)

from .config_flow_base import BaseOptionsFlow
from .const import (
    CONF_ALLOW_ACCOUNTS,
    CONF_CURRENCY,
    CONF_IGNORE_UNREALISTIC_PRICES,
    CONF_PAYMENT_METHOD,
    CONF_UPDATE_INTERVAL,
    DEFAULT_CURRENCY,
    PAYMENT_METHOD_BASE,
    PAYMENT_METHOD_CARD,
    PAYMENT_METHOD_LOWEST_FEES,
    PAYMENT_METHOD_PAYPAL,
    UPDATE_INTERVAL_HOURS,
)


class KeyforSteamOptionsFlow(BaseOptionsFlow):
    """Handle options flow for KeyforSteam."""

    def __init__(self, config_entry: config_entries.ConfigEntry) -> None:
        """Initialize options flow."""
        super().__init__()
        self._config_entry = config_entry

    async def async_step_init(self, user_input: Any = None) -> Any:
        """Handle options flow."""
        options = (
            self._config_entry.options
            if hasattr(self, "_config_entry") and self._config_entry
            else self.config_entry.options
        )
        data = (
            self._config_entry.data
            if hasattr(self, "_config_entry") and self._config_entry
            else self.config_entry.data
        )

        if user_input is not None:
            new_options = dict(options)
            new_options.update(user_input)
            return self.async_create_entry(title="", data=new_options)

        current_currency = options.get(
            CONF_CURRENCY, data.get(CONF_CURRENCY, DEFAULT_CURRENCY)
        )
        current_allow_accounts = options.get(
            CONF_ALLOW_ACCOUNTS, data.get(CONF_ALLOW_ACCOUNTS, False)
        )
        current_ignore_unrealistic = options.get(
            CONF_IGNORE_UNREALISTIC_PRICES,
            data.get(CONF_IGNORE_UNREALISTIC_PRICES, True),
        )
        current_payment_method = options.get(
            CONF_PAYMENT_METHOD,
            data.get(CONF_PAYMENT_METHOD, PAYMENT_METHOD_LOWEST_FEES),
        )
        current_update_interval = options.get(
            CONF_UPDATE_INTERVAL, data.get(CONF_UPDATE_INTERVAL, UPDATE_INTERVAL_HOURS)
        )

        currency_options: list[SelectOptionDict] = [
            {"value": "eur", "label": "EUR (€)"},
            {"value": "usd", "label": "USD ($)"},
            {"value": "gbp", "label": "GBP (£)"},
        ]

        payment_options: list[SelectOptionDict] = [
            {"value": PAYMENT_METHOD_BASE, "label": "base"},
            {"value": PAYMENT_METHOD_CARD, "label": "card"},
            {"value": PAYMENT_METHOD_PAYPAL, "label": "paypal"},
            {
                "value": PAYMENT_METHOD_LOWEST_FEES,
                "label": "lowest_fees",
            },
        ]

        return self.async_show_form(
            step_id="init",
            data_schema=vol.Schema(
                {
                    vol.Optional(
                        CONF_CURRENCY, default=current_currency
                    ): SelectSelector(
                        SelectSelectorConfig(
                            options=currency_options,
                            mode=SelectSelectorMode.DROPDOWN,
                        )
                    ),
                    vol.Optional(
                        CONF_ALLOW_ACCOUNTS, default=current_allow_accounts
                    ): BooleanSelector(BooleanSelectorConfig()),
                    vol.Optional(
                        CONF_IGNORE_UNREALISTIC_PRICES,
                        default=current_ignore_unrealistic,
                    ): BooleanSelector(BooleanSelectorConfig()),
                    vol.Optional(
                        CONF_PAYMENT_METHOD, default=current_payment_method
                    ): SelectSelector(
                        SelectSelectorConfig(
                            options=payment_options,
                            mode=SelectSelectorMode.DROPDOWN,
                            translation_key="payment_method",
                        )
                    ),
                    vol.Optional(
                        CONF_UPDATE_INTERVAL, default=int(current_update_interval)
                    ): NumberSelector(
                        NumberSelectorConfig(
                            min=1,
                            max=24,
                            step=1,
                            mode=NumberSelectorMode.BOX,
                            unit_of_measurement="h",
                        )
                    ),
                }
            ),
        )

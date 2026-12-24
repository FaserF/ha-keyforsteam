<!-- readme:header-start -->
<!-- ha-marketplace:exclude-start -->
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=03a9f4&height=200&section=header&text=KeyforSteam%20%28AllKeyShop%29&fontSize=44&fontColor=ffffff&fontAlignY=40&desc=Homeassistant%20integration%20to%20track%20keyforsteam%20game%20prices&descAlignY=68&descSize=18" alt="KeyforSteam (AllKeyShop) Banner" width="100%">
</p>
<!-- ha-marketplace:exclude-end -->

# KeyforSteam (AllKeyShop)

<!-- ha-marketplace:exclude-start -->
[![CI](https://github.com/FaserF/ha-keyforsteam/actions/workflows/ci.yml/badge.svg)](https://github.com/FaserF/ha-keyforsteam/actions/workflows/ci.yml)
[![Downloads (Current release)](https://img.shields.io/github/downloads/FaserF/ha-keyforsteam/latest/keyforsteam.zip?label=Downloads%20(Current%20release)&style=flat-square)](https://github.com/FaserF/ha-keyforsteam/releases)
[![GitHub Release](https://img.shields.io/github/v/release/FaserF/ha-keyforsteam?style=flat-square)](https://github.com/FaserF/ha-keyforsteam/releases)
[![License](https://img.shields.io/github/license/FaserF/ha-keyforsteam.svg?style=flat-square)](LICENSE)
[![Home Assistant Marketplace (fka HACS)](https://img.shields.io/badge/HA-Marketplace-blue.svg?style=flat-square)](https://my.home-assistant.io/redirect/marketplace_repository/?repository=FaserF/ha-keyforsteam&category=integration)
[![Add to Home Assistant](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=keyforsteam)
[![Documentation](https://img.shields.io/badge/docs-Astro_Starlight-blue.svg?style=flat-square)](https://faserf.github.io/ha-keyforsteam/)
<!-- ha-marketplace:exclude-end -->

Homeassistant integration to track keyforsteam game prices

## 🧭 Quick Links

| | | | |
| :--- | :--- | :--- | :--- |
| [📖 Docs](https://faserf.github.io/ha-keyforsteam/) | [✨ Features](#-features) | [📦 Installation](#-installation) | [🐛 Issues](https://github.com/FaserF/ha-keyforsteam/issues) |
| [🏠 All HA Projects](https://fabiseitz.de/ha) | [🤝 Contributing](#-contributing) | [❤️ Support](#-support-this-project) | [📄 License](#-license) |
<!-- readme:header-end -->

<!-- readme:docs-start -->
## 📖 Website, Live Demo & Documentation

> Explore the website & interactive documentation at **[https://faserf.github.io/ha-keyforsteam/](https://faserf.github.io/ha-keyforsteam/)** — featuring full-text search, dark/light mode, configuration guides, and FAQ.

[🛡️ Security](https://faserf.github.io/ha-keyforsteam/security/)
<!-- readme:docs-end -->

<!-- readme:auto-start -->

## 🏗️ Architecture Overview

Homeassistant integration to track keyforsteam game prices (`v2.1.6-dev0`)

- **Type:** `ha-integration`
- **Repository:** `https://github.com/FaserF/ha-keyforsteam`
- **HA Domain:** `keyforsteam` (`cloud_polling`)
- **Detected CLI Flags:** 3 option(s)

## 📋 Prerequisites

- Home Assistant `2026.11.0+`
- HACS / Home Assistant Marketplace (recommended) or manual copy

## 🚀 Quickstart

1. Install via **Home Assistant Marketplace (fka HACS)** or copy `custom_components/keyforsteam` into your HA `/config/custom_components/`.
2. Restart Home Assistant.
3. Go to **Settings → Devices & Services → Add Integration** and select **KeyforSteam (AllKeyShop)**.

## ⚙️ Configuration

| Key | Scope | Type | Description |
| :--- | :--- | :--- | :--- |
| `game_query` | `config:user` | `string/auto` | Game Name |
| `game_selection` | `config:select` | `string/auto` | Game |
| `currency` | `config:select, options:init` | `string/auto` | Currency |
| `allow_accounts` | `config:select, options:init` | `string/auto` | Include Accounts/Logins (often cheaper, not a key) |
| `ignore_unrealistic_prices` | `config:select, options:init` | `string/auto` | Ignore unrealistic prices (ignore <0.80€ or >70% price drops) |
| `payment_method` | `config:select, options:init` | `string/auto` | Payment Method (price comparison) |
| `privacy_accepted` | `config:privacy` | `string/auto` | I understand and accept this data processing |
| `sentinel_issues_opt_in` | `config:privacy` | `string/auto` | Optional: Share redacted error & diagnostic reports via HA Sentinel |
| `sentinel_analytics_opt_in` | `config:privacy` | `string/auto` | Optional: Share anonymous usage counters via HA Sentinel |
| `price_alert_threshold` | `options:init` | `option` | Price Alert Threshold |
| `update_interval` | `options:init` | `option` | Update Interval (hours) |

## 🔌 Services & Endpoints

**Home Assistant Services:** `keyforsteam.get_prices`

## 🔗 Automatic FaserF Ecosystem Connectors

| Connector | Protocol | Integration |
| :--- | :--- | :--- |
| **Home Assistant Supervisor / Core** | `native` | Standardized `faserf-ha-templates` / `faserf-addon-sdk` lifecycle & repairs |

## 🛠️ Troubleshooting

- `cannot_connect`: Unable to connect to the price tracking service.
- `invalid_auth`: Invalid authentication credentials.
- `invalid_selection`: Invalid game selection. Please try again.
- `invalid_url`: Invalid URL format.
- `no_games_found`: No games found matching your search. Please try a different search term.
- `no_prices_warning`: Warning: No prices found for this game. It might be unreleased or out of stock. 0.00€ will be used until prices are available. Click submit again to proceed.
- `no_results`: No matching results found. Please adjust your search.
- `privacy_required`: Please confirm the data processing notice to continue.
- `required`: This field is required.
- `timeout`: Connection timed out. Please try again.
- `unknown`: Unexpected error occurred.

<!-- readme:auto-end -->

<!-- readme:install-start -->
<!-- ha-marketplace:exclude-start -->
## 📦 Installation

### Home Assistant Marketplace (fka HACS) (Recommended)

1. Open **Home Assistant Marketplace** (or **HACS**) in Home Assistant.
2. Search for **ha-keyforsteam** (or add `https://github.com/FaserF/ha-keyforsteam` as a custom repository).
3. Download the integration and restart Home Assistant.
4. Add the integration via **Settings → Devices & Services → Add Integration** (`keyforsteam`).

> 💡 **Browse all FaserF Home Assistant integrations & add-ons:** [https://fabiseitz.de/ha](https://fabiseitz.de/ha)

<!-- ha-marketplace:exclude-end -->
<!-- readme:install-end -->

<!-- readme:support-start -->
## ❤️ Support This Project

> I maintain this project in my **free time** — bug hunting, new features, and testing on real hardware. Every donation helps keep open-source projects independent and 100% free.

<div align="center">

[![GitHub Sponsors](https://img.shields.io/badge/Sponsor%20on-GitHub-%23EA4AAA?style=for-the-badge&logo=github-sponsors&logoColor=white)](https://github.com/sponsors/FaserF)&nbsp;&nbsp;
[![PayPal](https://img.shields.io/badge/Donate%20via-PayPal-%2300457C?style=for-the-badge&logo=paypal&logoColor=white)](https://paypal.me/FaserF)

</div>

More sponsorship options: [https://github.com/sponsors/FaserF](https://github.com/sponsors/FaserF)
<!-- readme:support-end -->

<!-- readme:footer-start -->
## 🤖 Autonomous Agent Commands

Interact with `faserf-hermes-agent[bot]` in issues and pull requests:

- `@faserf-hermes-agent review` — Request an on-demand automated code review.
- `@faserf-hermes-agent resolve` — Request autonomous investigation and bugfix PR generation.
- `@faserf-hermes-agent help` — Display supported commands and capabilities.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome via the [issues page](https://github.com/FaserF/ha-keyforsteam/issues).

## 📄 License

Distributed under the [MIT License](LICENSE).
<!-- readme:footer-end -->

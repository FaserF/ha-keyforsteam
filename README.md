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
## 📖 Documentation & Guides

> Browse the interactive documentation UI at **[https://faserf.github.io/ha-keyforsteam/](https://faserf.github.io/ha-keyforsteam/)** — featuring full-text search, dark/light mode, configuration guides, and FAQ.

[🛡️ Security](https://faserf.github.io/ha-keyforsteam/security/)
<!-- readme:docs-end -->

<!-- readme:custom-start -->
[![Downloads (Current release)](https://img.shields.io/github/downloads/FaserF/ha-keyforsteam/latest/keyforsteam.zip?label=Downloads%20(Current%20release)&style=for-the-badge)](https://github.com/FaserF/ha-keyforsteam/releases)
<!-- ha-marketplace:exclude-end -->

Track game prices from **KeyForSteam** (AllKeyShop) directly in Home Assistant. Get real-time updates on the lowest prices, best deals, and seller information for your favorite games.

---

---

## ❤️ Support This Project

> I maintain this integration in my **free time alongside my regular job** — bug hunting, new features, and testing on real hardware. Test devices cost money, and every donation helps me stay independent and free up more time for open-source work.
>
> Donations are completely voluntary — but the more support I receive, the less I depend on other income sources and the more time I can realistically invest into these GitHub projects. 💪

<div align="center">

[![GitHub Sponsors](https://img.shields.io/badge/Sponsor%20on-GitHub-%23EA4AAA?style=for-the-badge&logo=github-sponsors&logoColor=white)](https://github.com/sponsors/FaserF)&nbsp;&nbsp;

</div>

---

## 🔌 Recommended Hardware & Ecosystem Links

| Device / Service | Integration Use Case | Link |
| :--- | :--- | :--- |
| **Home Assistant Green & Offizielle Smart-Home-Hardware** | Empfohlene Hardware-Basis für lokale Home Assistant Integrationen | [Offizielle Geräte-Seite →](https://fabiseitz.de/go/ha-hardware) |
| **Home Assistant Connect ZBT-1 (Zigbee / Thread)** | Lokales Zigbee2MQTT, ZHA & Matter-over-Thread Funknetz | [Offizielle Geräte-Seite →](https://fabiseitz.de/go/ha-zigbee) |

---

## Features ✨

- **Game Search**: Easily find and add games using the built-in search with autocomplete.
- **Price Tracking**: Monitor the lowest available price for any game in EUR, USD, or GBP.
- **Detailed Attributes**: Access seller names, all available offers, product URLs, and ratings.
- **Additional Sensors**: Separate entities for **Rating**, **Offer Count**, and **Stock Status**.
- **Manual Refresh**: Use the "Update Now" button to trigger an immediate price check.
- **HA Repairs Service**: Automatic notification if the API changes or data cannot be fetched (24h failure or 404 Not Found).
- **Diagnostics**: Detailed diagnostic information for easier troubleshooting.

---

## Supported Websites 🌍

This integration supports all localized versions of the AllKeyShop network. It automatically selects the best site based on your currency:

| Currency | Primary Website | URL |
|----------|-----------------|-----|
| **EUR**  | KeyForSteam (DE) | [keyforsteam.de](https://www.keyforsteam.de) |
| **USD**  | AllKeyShop (US) | [allkeyshop.com](https://www.allkeyshop.com) |
| **GBP**  | AllKeyShop (UK) | [allkeyshop.com](https://www.allkeyshop.com) |

*Note: The integration uses JSON-LD structured data from these sites to provide stable price tracking.*

---

<!-- ha-marketplace:exclude-start -->
## Installation 🛠️

### 1. Using Home Assistant Marketplace (fka HACS) (Recommended)

1. Open **Home Assistant Marketplace (fka HACS)**.
2. Go to **Integrations**.
3. Click the three dots in the top right and select **Custom repositories**.
4. Add `https://github.com/FaserF/ha-keyforsteam` (Category: Integration).
5. Search for **KeyForSteam** and click **Download**.

### 2. Manual Installation

1. Download the latest [release](https://github.com/FaserF/ha-keyforsteam/releases/latest).
2. Copy the `custom_components/keyforsteam` folder to your Home Assistant `<config_dir>/custom_components/` directory.
3. Restart Home Assistant.

---
<!-- ha-marketplace:exclude-end -->

## Configuration ⚙️

1. Navigate to **Settings** -> **Devices & Services**.
2. Click **Add Integration**.
3. Search for **KeyForSteam**.
4. **Step 1**: Enter the name of the game (e.g., "Grand Theft Auto V").
5. **Step 2**: Select the correct game from the dropdown, choose your preferred currency, and configure options.

### Ignore Unrealistic Prices 🛡️

Key reseller websites sometimes contain dummy or placeholder prices (e.g. `0.02€` or preorder deposits). To prevent these from skewing your statistics, the **"Ignore unrealistic prices"** option is enabled by default:

- **Absolute Floor**: Filters out all price offers below `0.80€` (or equivalent USD/GBP).
- **Outlier Detection**: Discards the lowest price if it is **70% or more cheaper** than the second cheapest price (indicating a massive drop/outlier).
- **Configuration**: This can be enabled/disabled during the setup flow or adjusted at any time in the integration's **Configure** (Options Flow) menu.

---

## Entity Details 📊

### Main Sensor (`sensor.keyforsteam_<game>_price`)

- **State**: Lowest current price.
- **Attributes**:
  - `low_price`: Current cheapest price.
  - `best_seller`: Name of the store offering the lowest price.
  - `offer_count`: Total number of stores selling the game.
  - `rating`: Average user rating of the game.
  - `top_offers`: List of the top 5 cheapest deals.
  - `product_url`: Direct link to the price comparison page.

### Rating Sensor (`sensor.keyforsteam_<game>_rating`)

- **State**: Average user rating (e.g., 4.5).
- **Attributes**: `rating_count`.

### Offer Count Sensor (`sensor.keyforsteam_<game>_offer_count`)

- **State**: Number of stores selling the game.

### Stock Status (`binary_sensor.keyforsteam_<game>_stock`)

- **State**: `on` if at least one offer is available.

### Price Alert (`binary_sensor.keyforsteam_<game>_price_alert`)

- **State**: `on` if price is below the threshold set in integration options.
- **Configuration**: Set the threshold in the integration's **Configure** menu.

### Image Entity (`image.keyforsteam_<game>_game_image`)

- **State**: Displays the cover image of the game.

### Budget Limit (`number.keyforsteam_<game>_budget_limit`)

- **State**: Persistent slider representing your personal budget threshold for purchasing the game.

### Price Drop Event (`event.keyforsteam_<game>_price_drop_event`)

- **Fires**: When the lowest price decreases.
- **Event Data**: `previous_price`, `current_price`, `difference`.

### Update Button (`button.keyforsteam_<game>_update`)

- **Action**: Immediately refresh the game data.

---

## Integration Actions ⚡

### `keyforsteam.get_prices`

Fetch top prices dynamically for any game without requiring persistent sensors.

- **Arguments**: `game_name` (e.g., `"Elden Ring"`)
- **Returns**:
  - `game_name`: The catalog match.
  - `url`: The comparison page URL.
  - `best_price`: The overall lowest price.
  - `offers`: List of the top 5 deals.

---

## Assist Sprachsteuerung 🗣️

Um Spielepreise per Sprachbefehl abzufragen, füge folgendes zu deiner `/config/configuration.yaml` hinzu:

```yaml
intent_script:
  GetKeyForSteamPrice:
    speech:
      text: "Das Spiel {{ game }} kostet aktuell {{ states('sensor.keyforsteam_' ~ game | lower | replace(' ', '_') ~ '_price') }} Euro."
```

Füge dann in `/config/custom_sentences/de/keyforsteam.yaml` folgendes ein:

```yaml
language: "de"
intents:
  GetKeyForSteamPrice:
    data:
      - sentences:
          - "wie viel kostet {game}"
          - "was kostet {game}"
```

---

## Data Source & API 🛠️

This integration uses a combination of two reliable methods to provide up-to-date gaming data:

### 1. Game Search API

For the initial search and autocomplete during setup, the integration accesses the **AllKeyShop Catalog API**:

- **Endpoint**: `https://www.allkeyshop.com/api/v2/vaks.php?action=gameNames`
- **Data**: A comprehensive list of over 195,000 games with their unique IDs and standard names.
- **Search Optimization**: The integration uses a custom scoring system to prioritize base games over DLCs and Map Packs.

### 2. Live Price Extraction (JSON-LD)

To avoid unstable web scraping and ensure high data accuracy, the integration extracts structured **JSON-LD (Schema.org)** data directly from the product pages:

- **How it works**: Every product page contains a hidden `<script type="application/ld+json">` block that contains the official product metadata (ID, Price, Seller, Availability).
- **Stability**: This is a standard format used for search engine optimization (SEO), making it much more stable than parsing HTML elements.
- **Auto-Selection**: The integration automatically chooses the best website based on your configured currency (see [Supported Websites](#supported-websites-🌍)).

---

## Automation Examples 🤖

<details>
<summary><b>1. Notify when price drops below target</b></summary>

```yaml
alias: "Game Price Drop: Call of Duty"
trigger:
  - platform: state
    entity_id: binary_sensor.keyforsteam_call_of_duty_black_ops_6_price_alert
    to: "on"
action:
  - service: notify.mobile_app_your_phone
    data:
      title: "🔥 Deal Alert: Black Ops 6"
      message: >
        The price for Black Ops 6 has dropped to {{ states('sensor.keyforsteam_call_of_duty_black_ops_6_price') }}€!
        Cheapest seller: {{ state_attr('sensor.keyforsteam_call_of_duty_black_ops_6_price', 'best_seller') }}
      data:
        url: "{{ state_attr('sensor.keyforsteam_call_of_duty_black_ops_6_price', 'product_url') }}"
```

</details>

<details>
<summary><b>2. Daily Price Summary</b></summary>

```yaml
alias: "Daily Gaming Deals Summary"
trigger:
  - platform: time
    at: "10:00:00"
action:
  - service: notify.persistent_notification
    data:
      title: "Morning Price Check"
      message: >
        GTA V: {{ states('sensor.keyforsteam_grand_theft_auto_v_price') }}€
        Elden Ring: {{ states('sensor.keyforsteam_elden_ring_price') }}€
        Factorio: {{ states('sensor.keyforsteam_factorio_price') }}€
```

</details>

<details>
<summary><b>3. Change Light Color when a Deal is Active</b></summary>

```yaml
alias: "Gaming Deal Visual Alert"
trigger:
  - platform: state
    entity_id:
      - binary_sensor.keyforsteam_game1_price_alert
      - binary_sensor.keyforsteam_game2_price_alert
    to: "on"
action:
  - service: light.turn_on
    target:
      entity_id: light.office_desk
    data:
      color_name: green
      brightness: 255
```

</details>

---

## Troubleshooting 🔍

If the sensor shows "Unknown" or hasn't updated in a while:

1. Enable debug logging in `configuration.yaml`:

   ```yaml
   logger:
     default: info
     logs:
       custom_components.keyforsteam: debug
   ```

2. Check the logs under **System** -> **Logs**.
3. If errors persist for 24h, check the **Repairs** section for a known API issue notification.

---

## Contributing 🤝

Contributions are welcome! Please feel free to submit a Pull Request.

---

## Disclaimer ⚖️

This integration is not an official product of AllKeyShop or KeyForSteam. It uses publicly available data provided for search engines. Please respect the terms of service of the website.
<!-- readme:custom-end -->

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

More sponsorship options: [https://fabiseitz.de/sponsor.html](https://fabiseitz.de/sponsor.html)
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

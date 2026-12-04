# Currency Decimal Places on Screen

A free Odoo 18 module: show the amounts of a currency without decimals on
screen, while accounting keeps computing with the currency's full precision.

![Currency Decimal Places on Screen](currency_display_digits/static/description/banner.png)

Odoo refuses to lower the decimal places of a currency once it has journal
items. With this module a currency gets **Amounts on Screen**: *As in
accounting* or *Without decimals*. Without decimals, 72,069,900.53 shows as
72,069,901 in forms, lists and totals, while journal items, taxes and
payments keep every cent. Printed documents are not affected.

- Odoo 18 Community and Enterprise; depends on `base` and `web`.
- Translations: English, Russian, Uzbek, German, Spanish, French, Italian,
  Portuguese (Brazil), Turkish, Polish, Arabic, Chinese (Simplified).
  Odoo 18 ships without Uzbek: add the language first.

## Branches

- `18.0` - Odoo 18 module
- `19.0` - Odoo 19 module
- `20.0` - Odoo 20 module

## Installation

Download the module from Odoo Apps, copy the `currency_display_digits` folder
into a directory on your `addons_path`, restart Odoo, update the Apps list and
install **Currency Decimal Places on Screen**.

## Usage

1. **Invoicing (or Accounting) › Configuration › Currencies**, open the
   currency.
2. Set **Amounts on Screen** to **Without decimals** and save.
3. Reload the page.

## License

LGPL-3. See [LICENSE](LICENSE).

## Author

[todoo.uz](https://todoo.uz)

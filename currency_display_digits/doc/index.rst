=================================
Currency Decimal Places on Screen
=================================

Shows the amounts of a currency without decimals on screen, while accounting
keeps computing with the currency's full precision.

Why
===

Odoo refuses to lower the decimal places of a currency once it has journal
items: its rounding decides whether entries balance and invoices are paid.
Often all that is wanted is not to see the cents.

Usage
=====

#. Open the currency: *Invoicing (or Accounting) > Configuration >
   Currencies*.
#. Set *Amounts on Screen*:

   As in accounting
       The default: amounts show with the currency's own decimals.
   Without decimals
       Amounts show rounded to whole units: 72,069,900.53 shows as
       72,069,901.

#. Save and reload the page.

What changes and what does not
==============================

* Every monetary field of that currency in the web client: forms, lists,
  totals and sums.
* Stored amounts, the currency's rounding factor and decimal places, journal
  entries and payments are not changed: they keep every cent.
* Printed documents (PDF) are not affected.
* Amounts can still be typed with decimals.
* Unit prices follow the *Product Price* decimal accuracy, not the currency,
  so they keep their own decimals.
* Switching back to *As in accounting* brings the decimals back on screen.

Requirements
============

* Odoo 20, Community or Enterprise.
* Depends on ``base`` and ``web``.

# Copyright todoo.uz. License LGPL-3.
{
    'name': 'Currency Decimal Places on Screen',
    # 19.0.2.0.0: Odoo Apps edition (store page, icon, translations).
    'version': '19.0.2.0.0',
    'category': 'Accounting/Accounting',
    'summary': 'Show the amounts of a currency without decimals on screen, '
               'while accounting keeps its full precision',
    'description': """
Currency Decimal Places on Screen
=================================
Odoo refuses to lower the decimal places of a currency once it has journal
items: its precision decides whether entries balance and invoices are paid.
Often all that is wanted is not to see the cents.

A currency gets **Amounts on Screen**: *As in accounting* or *Without
decimals*. The web client then shows every amount of that currency rounded
to whole units - forms, lists, totals, sums - while the books keep computing
with the currency's own precision. Without decimals, 72,069,900.53 shows as
72,069,901.

Set it on the currency: Invoicing (or Accounting) > Configuration > Currencies.
Printed documents (PDF) are not affected.
""",
    'author': 'todoo.uz',
    'maintainer': 'todoo.uz',
    'support': 'info@todoo.uz',
    'website': 'https://todoo.uz',
    'license': 'LGPL-3',
    'depends': ['base', 'web'],
    'data': [
        'views/res_currency_views.xml',
    ],
    'images': [
        'static/description/banner.png',
    ],
    'installable': True,
    'application': False,
}

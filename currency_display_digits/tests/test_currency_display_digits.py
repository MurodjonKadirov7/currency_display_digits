from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestCurrencyDisplayDigits(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.currency = cls.env['res.currency'].create({
            'name': 'XTS', 'symbol': 'T', 'rounding': 0.01,
            'position': 'after', 'active': True,
        })

    def _web_digits(self):
        # 18.0: the session currencies come from ir.http.get_currencies
        return self.env['ir.http'].get_currencies()[
            self.currency.id]['digits']

    def test_as_in_accounting_by_default(self):
        self.assertEqual(self.currency.screen_amount_format, 'accounting')
        self.assertEqual(self._web_digits(), [69, 2])

    def test_without_decimals_on_screen_only(self):
        self.currency.screen_amount_format = 'no_decimals'
        self.assertEqual(self._web_digits(), [69, 0])
        # The books still round to the tiyin.
        self.assertEqual(self.currency.round(10.456), 10.46)
        self.assertEqual(self.currency.decimal_places, 2)
        # The cached base result is not changed under the hood.
        self.currency.screen_amount_format = 'accounting'
        self.assertEqual(self._web_digits(), [69, 2])

    def test_format_on_screen(self):
        self.currency.screen_amount_format = 'no_decimals'
        currency = self.currency.with_context(lang='en_US')
        text = currency._format_on_screen(72069900.53)
        # Thousands separator is the language's own setting.
        lang = self.env['res.lang']._lang_get('en_US')
        self.assertEqual(
            text, lang.format('%.0f', 72069901, grouping=True)
            + '\N{NO-BREAK SPACE}T')

    def test_field_shown_without_developer_mode(self):
        # Without a request, developer-mode (base.group_no_one) nodes are
        # dropped from the arch (base/models/ir_ui_view.py, group_no_one).
        arch = self.env['res.currency'].get_views(
            [(False, 'form')])['views']['form']['arch']
        self.assertIn('name="screen_amount_format"', arch)

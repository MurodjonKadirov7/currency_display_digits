from odoo import fields, models
from odoo.tools import float_round
from odoo.tools.misc import get_lang


class ResCurrency(models.Model):
    _inherit = 'res.currency'

    # Screen only: the books keep the currency's own precision (rounding /
    # decimal_places), which Odoo refuses to lower once there are entries.
    screen_amount_format = fields.Selection(
        [('accounting', 'As in accounting'),
         ('no_decimals', 'Without decimals')],
        string='Amounts on Screen', required=True, default='accounting',
        help="How amounts of this currency show on screen. Without decimals: "
             "rounded to whole units (100.50 shows as 101). Accounting keeps "
             "the currency's own precision; printed documents are not "
             "affected.")

    def _screen_digits(self):
        self.ensure_one()
        return 0 if self.screen_amount_format == 'no_decimals' \
            else self.decimal_places

    def _format_on_screen(self, amount):
        """The amount with the currency symbol as the screen shows it, for
        strings the server builds itself (tooltips, tiles)."""
        self.ensure_one()
        digits = self._screen_digits()
        # As in odoo.tools.misc.formatLang: the user's language.
        lang = self.env['res.lang'].browse(get_lang(self.env).id)
        value = float_round(amount or 0.0, precision_digits=digits)
        formatted = lang.format('%%.%sf' % digits, value, grouping=True)
        if not self.symbol:
            return formatted
        nbsp = '\N{NO-BREAK SPACE}'
        if self.position == 'after':
            return '%s%s%s' % (formatted, nbsp, self.symbol)
        return '%s%s%s' % (self.symbol, nbsp, formatted)

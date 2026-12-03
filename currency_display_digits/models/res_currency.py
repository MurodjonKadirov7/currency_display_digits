from odoo import api, fields, models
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

    @api.model
    def get_all_currencies(self):
        # The web client takes the digits of every monetary field from here.
        # The base method is ormcached: its dicts are left untouched and
        # copies are returned; the format is read each time, so a change
        # shows without clearing the cache.
        currencies = super().get_all_currencies()
        screen = {
            c.id: c._screen_digits()
            for c in self.sudo().browse(list(currencies))
        }
        return {
            currency_id: dict(info, digits=[69, screen.get(currency_id, info['digits'][1])])
            for currency_id, info in currencies.items()
        }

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

from odoo import models


class IrHttp(models.AbstractModel):
    _inherit = 'ir.http'

    def get_currencies(self):
        # 18.0: the web client takes the digits of every monetary field from
        # the session currencies, built by this method
        # (web/models/ir_http.py:126, :193 and :210-217; 19.0 moved it to
        # res.currency.get_all_currencies). The base method is ormcached: its
        # dicts are left untouched and copies are returned; the format is read
        # each time, so a change shows without clearing the cache.
        currencies = super().get_currencies()
        screen = {
            c.id: c._screen_digits()
            for c in self.env['res.currency'].sudo().browse(list(currencies))
        }
        return {
            currency_id: dict(info, digits=[69, screen.get(currency_id, info['digits'][1])])
            for currency_id, info in currencies.items()
        }

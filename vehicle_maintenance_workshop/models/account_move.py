from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError


class AccountMove(models.Model):
    # Estende la fattura standard di Odoo per collegarla all'intervento che l'ha generata.
    _inherit="account.move"

    workorder_id = fields.Many2one(
        "vehicle.workorder",
        string = "Intervento",
        required=True
    )

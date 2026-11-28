from odoo import models, fields, api


class WorkorderType(models.Model):
    _name = "vehicle.workorder.type"
    _description = "Workorder Types Model"

    name = fields.Char(string="Nome")

    ricambi_ids = fields.One2many(
        'vehicle.workorder.type.product',
        "workorder_id",
        string='Prodotti collegati',
        required=True
    )

    


    
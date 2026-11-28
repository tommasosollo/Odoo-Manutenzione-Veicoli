from odoo import models, fields, api


class WorkorderType(models.Model):
    # Raggruppa i ricambi normalmente associati a una categoria di intervento.
    _name = "vehicle.workorder.type"
    _description = "Workorder Types Model"

    name = fields.Char(string="Nome")

    ricambi_ids = fields.One2many(
        'vehicle.workorder.type.product',
        "workorder_id",
        string='Prodotti collegati',
        required=True
    )

    


    
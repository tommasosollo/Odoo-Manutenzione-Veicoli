from odoo import models, fields, api


class WorkorderTypeProduct(models.Model):
    # Collega una tipologia di intervento a un prodotto e alla quantità standard da utilizzare.
    _name = "vehicle.workorder.type.product"
    _description = "Workorder Types x Products Model"

    workorder_id = fields.Many2one(
        "vehicle.workorder.type",
        string="Intervento Associato",
        required=True
    )
    
    product_id = fields.Many2one(
        comodel_name='product.product',
        string='Prodotto collegati',
        required=True
    )

    quantita = fields.Integer("Quantita utilizzata", default=1)

    


    
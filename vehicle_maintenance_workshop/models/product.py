from odoo import models, fields, api

class ProductProduct(models.Model):
    # Estende i prodotti standard con il controllo delle quantità utilizzate dall'officina.
    _inherit = "product.product"

    
    quantita_totale = fields.Integer(string="Quantita Totale", default = 0)
    
    quantita_rimasta = fields.Integer(string="Quantità Rimasta", compute="_compute_quantita_rimasta", store=False)

    quantita_utilizzata_ids = fields.One2many(
        "vehicle.workorder.ricambio",
        "product_id",
        string="Quantita Utilizzata"
    )

    @api.depends("quantita_utilizzata_ids.quantita")
    def _compute_quantita_rimasta(self):
        # La giacenza disponibile è data dal totale iniziale meno tutte le quantità riservate negli interventi.
        for rec in self:
            rec.quantita_rimasta = rec.quantita_totale - sum(i.quantita for i in rec.quantita_utilizzata_ids)
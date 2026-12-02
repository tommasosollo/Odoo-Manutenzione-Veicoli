from odoo import models, fields, api, _
from odoo.exceptions import ValidationError, UserError


class WorkorderRicambio(models.Model):
    # Rappresenta una riga di ricambio usato in un intervento.
    _name = "vehicle.workorder.ricambio"
    _description = "Ricambi Usati in Workorder"

    workorder_id = fields.Many2one("vehicle.workorder", required=True, ondelete="cascade", string="Intervento")
    product_id = fields.Many2one("product.product", string="Prodotto", required=True)

    quantita = fields.Float(string="Quantità", default=1)

    prezzo = fields.Float(
        string="Prezzo di Vendita",
        store=False,
        readonly=False,
        compute="_compute_prezzo"
    )

    costo = fields.Float(
        string="Costo Unitario",
        related="product_id.standard_price",
        store=False,
        readonly=True 
    )

    subtotal = fields.Float(
        string="Totale Riga",
        compute="_compute_subtotal",
        store=True
    )

    quantita_rimasta = fields.Integer(
        string="Quantità Rimasta",
        compute="_compute_quantita_rimasta",
        store=False,
    )

    
    last_good_price = fields.Float(default=0)

    is_added_by_user = fields.Boolean(default=True)

    @api.depends("costo", "quantita")
    def _compute_subtotal(self):
        # Calcola il valore della riga moltiplicando prezzo unitario e quantità.
        for rec in self:
            rec.subtotal = rec.prezzo * rec.quantita


    @api.depends('product_id.quantita_totale', 'quantita', 'product_id.quantita_utilizzata_ids')
    def _compute_quantita_rimasta(self):
        # Esclude la riga corrente dal totale già utilizzato per mostrare la disponibilità residua.
        for rec in self:
            used = sum(i.quantita for i in rec.product_id.quantita_utilizzata_ids if i != rec)
            rec.quantita_rimasta = rec.product_id.quantita_totale - used - rec.quantita

            
    
    @api.constrains('quantita')
    def _check_quantita(self):
        for rec in self:
            # Verifica la disponibilità dinamica escludendo la quantità della stessa riga in modifica.
            used = sum(i.quantita for i in rec.product_id.quantita_utilizzata_ids if i != rec)
            remaining = rec.product_id.quantita_totale - used
            if rec.quantita > remaining:
                raise ValidationError(
                    f"Non ci sono abbastanza pezzi in magazzino! Quantità disponibile: {remaining}"
                )
            if rec.quantita < 0:
                raise ValidationError("La quantità non può essere negativa!")

    @api.depends('product_id', 'workorder_id')
    def _compute_prezzo(self):
        for rec in self:
            if rec.product_id and rec.workorder_id.stato == 'bozza':
                rec.prezzo = rec.product_id.lst_price
                rec.last_good_price = rec.prezzo
            else: 
                rec.prezzo = rec.last_good_price

    
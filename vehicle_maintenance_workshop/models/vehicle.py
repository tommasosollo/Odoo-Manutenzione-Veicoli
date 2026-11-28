from odoo import models, fields, api
from datetime import timedelta, datetime

class Vehicle(models.Model):
    # Modello principale dei veicoli gestiti dall'officina.

    _name = "vehicle.vehicle"
    _description = "Vehicle Model"

    # Dati identificativi e anagrafici del veicolo.
    targa = fields.Char(string="Targa", required=True)

    marca = fields.Char(string="Marca", required=True)

    modello = fields.Char(string="Modello", required=True)

    anno = fields.Char(
            string='Anno Immatricolazione',
            default=lambda self: datetime.now().year,
            required=True
        )
    
    proprietario_id = fields.Many2one(
        "res.partner", 
        string="Proprietario Veicolo",
        help="Collegamento al proprietario da res.partner",
        required=True
        )
    
    km_attuali = fields.Integer(string="Chilometri",
                                required=True)
    
    data_ultima_revisione = fields.Date(string="Data Ultima Revisione",
                                        default = False,
                                        store = True)

    @api.onchange("data_ultima_revisione")
    def _compute_prox_revisione(self):
        # Ricalcola la revisione proposta un anno dopo l'ultima revisione registrata.
        if self.data_ultima_revisione:
            retval = self.data_ultima_revisione + timedelta(days=365)
        else:
            retval = fields.Date.today() + timedelta(days=365)
        return retval
    
    data_prox_revisione = fields.Date(string="Data Prossima Revisione",
                                      default = _compute_prox_revisione,
                                      store=True
                                      )
    
    # Contatori mostrati nei pulsanti statistici della scheda veicolo.
    num_interventi = fields.Integer(
        string=" Interventi",
        compute="_compute_intervention_count"
    )
    num_fatture = fields.Integer(
        string=" Fatture",
        compute="_compute_invoice_count"
    )

    @api.depends()
    def _compute_intervention_count(self):
        # Conta gli interventi associati alla scheda del veicolo.
        for rec in self:
            if(not rec.targa): rec.num_interventi = 0
            else: rec.num_interventi = self.env["vehicle.workorder"].search_count([("vehicle_id", "=", rec.id)])

    @api.depends()
    def _compute_invoice_count(self):
        # Conta soltanto le fatture cliente collegate agli interventi del veicolo.
        for rec in self:
            workorders = self.env["vehicle.workorder"].search([
                ("vehicle_id", "=", rec.id)
            ])

            rec.num_fatture = self.env["account.move"].search_count([
                ("workorder_id", "in", workorders.ids),
                ("move_type", "=", "out_invoice")
            ])

    _sql_constraints = [
        ('unique_targa', 'unique(targa)', 'La targa deve essere univoca!')
    ]

    def action_invoice(self):
        # Apre l'elenco delle fatture cliente generate per questo veicolo.
        self.ensure_one()

        workorders = self.env["vehicle.workorder"].search([
            ("vehicle_id", "=", self.id)
        ])

        invoices = self.env["account.move"].search([
            ("workorder_id", "in", workorders.ids),
            ("move_type", "=", "out_invoice")
        ])

        return {
            'type': 'ir.actions.act_window',
            'name': 'Fatture',
            'res_model': 'account.move',
            'view_mode': 'list,form',
            'domain': [('id', 'in', invoices.ids)],
            'target': 'current',
        }
    

    # Dati mostrati come nome descrittivo nelle selezioni e nei collegamenti.

    def _compute_display_name(self):
        for rec in self:
            rec.display_name = f"[{rec.targa}] {rec.marca} {rec.modello}"
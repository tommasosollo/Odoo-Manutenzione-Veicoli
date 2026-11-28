from odoo import models, fields, api, _
from odoo.exceptions import ValidationError, UserError


class Workorder(models.Model):
    # Contiene i dati operativi di un intervento e coordina fatturazione e stato di avanzamento.
    _name = "vehicle.workorder"
    _description = "Workorders Model"

    reference = fields.Char(string="N. Intervento", default="New")

    vehicle_id = fields.Many2one(
        "vehicle.vehicle",
        string = "Veicolo",
        required=True
    )

    tipo_intervento_ids = fields.Many2many(
        "vehicle.workorder.type",
        "rel_vehicle_workorder_type",
        "workorder_id",
        "workorder_type_id",
        string="Tipologie Interventi"
    )

    stato = fields.Selection(
        [
            ("bozza", "Bozza"),
            ("confermato", "Confermato"),
            ("in_corso", "In Corso"),
            ("completato", "Completato"),
            ("fatturato", "Fatturato"),
            ("cancellato", "Cancellato")
        ],
        default="bozza",
        string="Stato"
    )

    ricambi_usati_ids = fields.One2many(
        "vehicle.workorder.ricambio",
        "workorder_id",
        string="Ricambi Usati",
    )

    ore_lavorate = fields.Integer(string="Ore Lavorate")

    fattura_id = fields.Many2one('account.move')

    cliente_id = fields.Many2one(
        "res.partner",
        string="Cliente",
        required=True
    )

    costo_totale = fields.Float(
        string="Costo Totale",
        compute="_compute_costo_totale"
    )

    @api.depends("ricambi_usati_ids.subtotal")
    @api.onchange("ricambi_usati_ids", "ore_lavorate")
    def _compute_costo_totale(self):
        # Somma il totale dei ricambi e il costo delle ore usando il prodotto "Ore Lavoro".
        for rec in self:
            rec.costo_totale = sum(line.subtotal for line in rec.ricambi_usati_ids) + rec.ore_lavorate * self.env['product.product'].search([('name', '=', 'Ore Lavoro')], limit=1).standard_price

    # Generazione dei riferimenti e metodi generali dell'intervento.

    @api.model_create_multi
    def create(self, vals_list):
        # Assegna un numero progressivo al nuovo intervento usando la sequenza configurata.
        for vals in vals_list:
            if not vals.get('reference') or vals['reference'] == 'New':
                vals['reference'] = self.env['ir.sequence'].next_by_code('vehicle.workorder')
        return super().create(vals_list)

    def _compute_display_name(self):
        for rec in self:
            rec.display_name = f"[{rec.reference}] {rec.vehicle_id.targa}"

    def action_conferma(self):
        # Conferma l'intervento dopo la creazione in stato bozza.
        for rec in self:
            rec.stato='confermato'

    def action_in_corso(self):
        # Segnala l'avvio dell'attività in officina.
        for rec in self:
            rec.stato='in_corso'

    def action_completato(self):
        # Chiude il lavoro operativo lasciando possibile la successiva fatturazione.
        for rec in self:
            rec.stato='completato'

    def action_cancella(self):
        # Annulla l'intervento senza creare una fattura.
        for rec in self:
            rec.stato='cancellato'

    def action_fatturato(self):
        # Crea la fattura cliente con ricambi e ore, quindi registra il documento sull'intervento.
        for rec in self:
            if rec.stato == 'fatturato':
                continue
            
            # Passa allo stato fatturato solo dopo che i dati essenziali sono stati verificati.
            rec.stato = 'fatturato'

            # Impedisce la generazione di una fattura priva sia di ricambi sia di ore lavorate.
            if not rec.ricambi_usati_ids and rec.ore_lavorate == 0:
                raise UserError("Non ci sono ore di lavoro o ricambi da fatturare.")

            # Prepara l'intestazione della fattura e collega il documento all'intervento.
            invoice_vals = {
                'move_type': 'out_invoice',
                'partner_id': rec.cliente_id.id if rec.cliente_id else False,
                'workorder_id': rec.id,
                'invoice_origin': rec.reference,
                'invoice_line_ids': [],
            }

            # Inserisce una riga distinta per ciascun ricambio utilizzato.
            for r in rec.ricambi_usati_ids:
                line_vals = (0, 0, {
                    'product_id': r.product_id.id,
                    'quantity': r.quantita,
                    'price_unit': r.prezzo,
                    'name': r.product_id.name,
                })
                invoice_vals['invoice_line_ids'].append(line_vals)

            # Inserisce il prodotto standard "Ore Lavoro" quando sono presenti ore fatturabili.
            if rec.ore_lavorate > 0:
                service_product = self.env['product.product'].search([('name', '=', 'Ore Lavoro')], limit=1)
                if not service_product:
                    raise UserError("Creare un prodotto di tipo Servizio chiamato 'Ore Lavoro'.")
                line_vals = (0, 0, {
                    'product_id': service_product.id,
                    'quantity': rec.ore_lavorate,
                    'price_unit': service_product.standard_price,
                    'name': service_product.name,
                })
                invoice_vals['invoice_line_ids'].append(line_vals)

            # Crea la fattura e conserva il riferimento per poterla riaprire dalla scheda intervento.
            invoice = self.env['account.move'].create(invoice_vals)

            rec.fattura_id = invoice.id


    def action_invoice(self):
        # Riapre la fattura collegata, se l'intervento è già stato fatturato.
        self.ensure_one()

        if not self.fattura_id:
            return False

        return {
            'type': 'ir.actions.act_window',
            'name': 'Fattura',
            'res_model': 'account.move',
            'view_mode': 'form',
            'res_id': self.fattura_id.id,
            'target': 'current',
        }

    @api.onchange("tipo_intervento_ids")
    def _onchange_tipo_intervento_ids(self):
        # Ricostruisce automaticamente l'elenco dei ricambi secondo le tipologie selezionate.
        for record in self:
            prodotti = record.tipo_intervento_ids.mapped("ricambi_ids")

            record.ricambi_usati_ids = None

            for prodotto in prodotti:
                record.ricambi_usati_ids += self.env["vehicle.workorder.ricambio"].new({
                    "product_id": prodotto.product_id,
                    "quantita": prodotto.quantita,
                })
from datetime import timedelta

from odoo import fields, models, api
from odoo.exceptions import ValidationError


class ModelName(models.Model):
    _inherit = 'account.move'
    product_count = fields.Integer(compute='_compute_product_amount' , string='Products' , store=True)
    need_followup=fields.Boolean(string='Need Followup')




    @api.depends('invoice_line_ids')
    def _compute_product_amount(self):
        for rec in self:
            if rec.move_type in ('out_invoice', 'out_refund'):
                lines=rec.invoice_line_ids
                rec.product_count=len(lines)

    @api.constrains('state', 'invoice_line_ids')
    def _check_invoice_lines_on_post(self):
        for rec in self:
            if rec.state == 'posted' and not rec.invoice_line_ids:
                raise ValidationError(
                    'You cannot post an invoice without product lines.'
                )

    def corn_invoice_due_date(self):

        date_need=fields.Date.today() - timedelta(days=7)

        domain = [('move_type', '=', 'out_invoice'),('state','=','posted'),('invoice_date_due','<',date_need) ,('payment_state','!=','paid') ]

        invoces=self.search(domain,limit=30)

        invoces.write({'need_followed': True})


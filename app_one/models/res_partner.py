from odoo import models ,fields


class ResPartner(models.Model):
    _inherit = 'res.partner'

    price = fields.Float(string="Price", default=100)

    property_id= fields.Many2one('property',default='property1')


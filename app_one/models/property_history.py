from  odoo import models,fields,api
from odoo.exceptions import ValidationError
from odoo.tools import unique


class PropertyHistory(models.Model):
    _name = 'property.history'
    _description = 'History'



    user_id=fields.Many2one('res.users')
    property_id=fields.Many2one('property')
    old_state=fields.Char()
    new_state=fields.Char()
    reason=fields.Char()
    line_ids=fields.One2many('property.history.line','property_line_id')



class PropertyHistoryLine(models.Model):
    _name='property.history.line'

    property_line_id=fields.Many2one('property.history')
    description=fields.Char()
    area=fields.Float()

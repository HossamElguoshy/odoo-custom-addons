from odoo import fields,models,api

class ChangeClass(models.TransientModel):
    _name = 'change.state'

    property_id=fields.Many2one('property',)
    state=fields.Selection([
        ('draft','Draft'),
        ('pending','Pending')
    ],required=True)
    reason=fields.Char(required=True)

    def change_action(self):
       if self.property_id.state =='closed':
           self.property_id.state=self.state
           self.property_id.create_history_record('closed',self.state,self.reason)

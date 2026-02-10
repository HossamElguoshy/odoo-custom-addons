from odoo import fields, models, api

class WizardArchived(models.TransientModel):
    _name = 'archived.wizard'

    to_do_id = fields.Many2one('todo.task',default=lambda self: self.env.context.get('active_id'))

    active = fields.Boolean(default=True)

    message=fields.Char( default=' do you went archived this field')


    def action_archive(self):
        self.to_do_id.active= False
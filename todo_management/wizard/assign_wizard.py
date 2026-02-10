from odoo import fields, models, api


class AssignWizard(models.TransientModel):
    _name = 'assign.wizard'
    _description = 'assign_wizard'
    to_do_id=fields.Many2one('todo.task')
    task_name = fields.Char()
    assign_to = fields.Many2many(
        'res.partner',
        string='Assigned To',

    )

    def assign_to_todo(self):
     self.env['todo.task'].create({
         'task_name':self.task_name,
          'assign_to':self.assign_to
     })


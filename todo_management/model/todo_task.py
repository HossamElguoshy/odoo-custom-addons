

from odoo import models , fields ,api

from odoo.exceptions import ValidationError


class ToDoTask(models.Model):
    _name = 'todo.task'
    _description = 'todo_task'
    _rec_name = 'task_name'
    ref=fields.Char(default='New')
    task_name=fields.Char()
    assign_to = fields.Many2many(
        'res.partner',
        string='Assigned To',
        default=lambda self: [(6, 0, [self.env.user.partner_id.id])]
    )
    description=fields.Char()
    due_date=fields.Date()
    estimated_time=fields.Float("Estimated_Time")
    total_time=fields.Float(compute='_compute_total_time',string='Total time for tasks',store=True)

    state=fields.Selection([('new','New'),('in_progress','In_progress'),('complete','Complete'),('close','Close')])

    line_ids=fields.One2many('line.task','task_id')
    active = fields.Boolean('Active', default=True)
    is_later=fields.Boolean()

    def action_new(self):
        for rec in self:
            rec.state='new'

    def action_in_progress(self):
        for rec in self:
            rec.state = 'in_progress'

    def action_complete(self):
        for rec in self:
            rec.state = 'complete'

    def action_close(self):
        for rec in self:
            rec.state = 'close'


    def _check_due_date(self):
        tasks_ids=self.search([])
        for rec in tasks_ids:
            if rec.due_date < fields.Date.today():
                rec.is_later=True


    @api.depends('line_ids.time')
    def _compute_total_time(self):
        for rec in self:
            rec.total_time=sum(line.time for line in rec.line_ids)  # genertor expression

    @api.constrains('line_ids','estimated_time')
    def _check__estimated_time(self):
        for rec in self:
            if rec.estimated_time < rec.total_time:
                raise ValidationError(f" Estimated time{rec.estimated_time} must be greater than sum total time of tasks {rec.total_time}")

    @api.model
    def create(self, vals):
        rec=super().create(vals)
        if rec.ref=='New':
            rec.ref=self.env['ir.sequence'].next_by_code('todo_task_seq')
        return rec

    def write(self, vals):
        res=super().write(vals)
        for record in self:
            if record.state=='close':
                raise ValidationError("can not update because the task is colsed")
        return res

    def open_wizard_assign(self):
        action=self.env.ref('todo_management.assign_wizard_action').read()[0]
        return action

    def open_wizard_archived(self):

        action = self.env.ref('todo_management.archived_wizard_action').read()[0]
        return action

class LineTask(models.Model):
    _name="line.task"

    description=fields.Char("Description")
    time=fields.Float("Time")
    date=fields.Date("Date")
    task_id=fields.Many2one('todo.task')








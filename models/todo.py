from odoo import api, fields, models

class TodoTask(models.Model):
    _name = "todo.task"
    _description = "Task"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(required=True)
    description = fields.Text(tracking=True)
    due_date = fields.Date(required=True, tracking=True)
    assign_to = fields.Many2one("res.users", required=True)
    status = fields.Selection([('new', 'New'), ('in_progress', 'In Progress'), ('completed', 'Completed')], default='new')

    def action_new(self):
        for rec in self:
            rec.status = 'new'

    def action_progress(self):
        for rec in self:
            rec.status = 'in_progress'

    def action_completed(self):
        for rec in self:
            rec.status = 'completed'
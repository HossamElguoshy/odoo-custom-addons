from  odoo import models,fields,api
from odoo.exceptions import ValidationError
from odoo.tools import unique


class Property(models.Model):
    _name = 'property'
    _description = 'Property'
    _inherit = ['mail.thread', 'mail.activity.mixin']


    id=fields.Integer()
    ref=fields.Char(default='New',readonly=True)
    name=fields.Char(required=True, tracking=True)
    description=fields.Text(size=500)
    postcode=fields.Char(required=True)
    date_availability=fields.Date()
    expect_selling_date=fields.Date()
    is_late=fields.Boolean()
    expected_price=fields.Float(digits=(0,4) , tracking=True) # digits be with type float (number of digits before comme)
    selling_price=fields.Float()
    diff=fields.Float(compute="_compute_diff",store=True)
    bedrooms=fields.Integer()
    living_area=fields.Integer()
    facades=fields.Integer()
    garage=fields.Boolean()
    garden=fields.Boolean()
    garden_area=fields.Integer(default=50)
    garden_orientation=fields.Selection([
        ('north','North'),
        ('south','South'),
        ('east','East'),
        ('west','West')
    ])

    owner_id=fields.Many2one('owner') #many2one in side property
    tag_ids=fields.Many2many('tag')
    state=fields.Selection([   #work flow
        ('draft','Draft'),
        ('pending','Panding'),
        ('sold','Sold'),
        ('closed','Closed')

        ], default='draft')
    owner_adderss=fields.Text(related='owner_id.address') #related field
    line_ids=fields.One2many('property.line','property_id')

    active = fields.Boolean('Active', default=True)   # archiving archived اركيفنج







    _sql_constrains = [
        ('uniqueName', 'unique("name")', 'the name is exit!')
    ]

    @api.depends('selling_price','expected_price')
    def _compute_diff(self):
        for rec in self:
            rec.diff=rec.expected_price-rec.selling_price

    @api.onchange('expected_price')
    def _onchange_price(self):
        for rec in self:
            print('onchange')
            return {
                'warning':{'title':'warning','message':'negative value','type':'notification'}
            }
    def action_draft(self):
        for rec in self:
            rec.create_history_record(rec.state,'draft')
            rec.state='draft'

    def action_pending(self):
        for rec in self:
            rec.create_history_record(rec.state, 'pending')
            rec.state = 'pending'

    def action_sold(self):
        for rec in self:
            rec.create_history_record(rec.state, 'sold')
            rec.state = 'sold'

    def action_closed(self):
        for rec in self:
            rec.create_history_record(rec.state, 'closed')
            rec.state = 'closed'


    def check_expect_selling_date(self):
         print('cron job')
         property_ids =self.search([])
         for rec in property_ids:
            if rec.expect_selling_date and rec.expect_selling_date < fields.Date.today():
                rec.is_late = True

    def create_history_record(self ,OldState,NewState,Reason=''):
        for rec in self:
            rec.env['property.history'].create({
                'user_id':rec.env.uid,
                'property_id' :rec.id,
                'old_state':OldState,
                'new_state':NewState,
                'reason':Reason or '',
                'line_ids':[(0,0,{'description':line.description,'area':line.area})for line in rec.line_ids]
            })
    def action_open_change_state_wizard(self):
        action=self.env['ir.actions.actions']._for_xml_id('app_one.change_state_wizard_action')
        action['context']={'default_property_id':self.id}
        return action

    # CRUD OPERATION CREATE READ UPDATE DELETE
    @api.model_create_multi  # vals is dict
    def create(self,vals):
        rec=super().create(vals)
        if rec.ref=='New':
          rec.ref=self.env['ir.sequence'].next_by_code('property_seq')

        return rec
    @api.model
    def _search(self, domain, offset=0, limit=None, order=None, access_rights_uid=None):
        rec= super()._search(domain, offset=0, limit=None, order=None, access_rights_uid=None)
        print("in side read")
        return rec
    def write(self, vals):
        rec=super().write(vals)
        print('inside write')
        return rec
    def unlink(self):
        rec=super().unlink()
        print("in delete")
        return rec
    @api.constrains('bedrooms')
    def _check_badrooms_greater_zero(self):
        for rec in self:
          if  rec.bedrooms==0 :
              raise ValidationError('you must enter the badrooms')
    def action_env(self):
        print(self.env['owner'].create({
            'name':'name 1one',
            'phone':'phone1 one'

        }))
    def action_open_owner_form(self):
        action=self.env['ir.actions.actions']._for_xml_id('app_one.owner_action')
        view_id=self.env.ref('app_one.owner_view_form').id
        action['res_id'] = self.owner_id.id
        action['views']=[[view_id,'form']]

        return action


class PropertyLine(models.Model):
    _name = 'property.line'
    _description = 'Property lines'

    property_id=fields.Many2one('property')
    area=fields.Float()
    description=fields.Char()


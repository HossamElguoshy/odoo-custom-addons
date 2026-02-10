from  odoo import models,fields


class Owner(models.Model):
    _name = 'owner'

    name=fields.Char()
    phone=fields.Char()
    address=fields.Text()
    property_ids=fields.One2many('property','owner_id')
    photo=fields.Image( max_width=128, max_height=128)


    _sql_constrains = [
        ('uniqueName', 'unique("name")', 'the name is exit!')
    ]





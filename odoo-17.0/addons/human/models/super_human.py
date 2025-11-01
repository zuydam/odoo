from odoo import models, fields
class SuperHuman(models.Model):
    _name='super.human.model'
    _inherit = 'human.model'
    _description = 'Super Human Model'

    super_power = fields.Char(string ='Năng lực đặc biệt')
    skill = fields.Selection([
        ('strength', 'Sức mạnh'),
        ('invisibility', 'Vô hình'),
        ('flight', 'Bay'),
        ('telepathy', 'Thần giao cách cảm')
    ], string='Kỹ năng')
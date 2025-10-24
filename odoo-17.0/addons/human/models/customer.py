from odoo import models, fields
class Customer(models.Model):
    _name = 'customers.model'
    _inherits = {'human.model': 'human_id'}
    _description = 'Customer Model'

    human_id = fields.Many2one('human.model', string='Human Reference', required=True, ondelete='cascade')
    customers = fields.Char(string='Mã khách hàng')
    loyalty_points = fields.Integer(string='Điểm khách hàng thân thiết', default=0)
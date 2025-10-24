from odoo import models, fields
class Human(models.Model):
    _name = 'human.model'
    _description = 'Human Model'

    name=fields.Char(string='Tên', required=True)
    age=fields.Integer(string='Tuổi')
    gender=fields.Selection([
        ('male', 'Nam'),
        ('female', 'Nữ'),
        ('other', 'Khác')
    ], string='Gioi tính')
    address=fields.Text(string='Địa chỉ')
    phone=fields.Char(string='Số điện thoại')
    email=fields.Char(string='Email')
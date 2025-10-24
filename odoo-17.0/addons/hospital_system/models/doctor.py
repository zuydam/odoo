# -*- coding: utf-8 -*-

from odoo import models, fields, api, _


class HospitalDoctor(models.Model):
    _name = 'hospital.doctor'
    _description = 'Bác sĩ'
    _inherit = ['mail.thread', 'mail.activity.mixin']
#các thuộc tính như name, specialization, phone, email, address, license_number,
#  experience_years, consultation_fee, available_days,
#  working_hours_start, working_hours_end, notes, state, appointment_ids, appointment_count
    name = fields.Char(string='Họ và tên', required=True, tracking=True)
    doctor_id = fields.Char(string='Mã bác sĩ', required=True, copy=False, readonly=True,
                           default=lambda self: _('New'))
    specialization = fields.Char(string='Chuyên khoa', required=True, tracking=True)
    phone = fields.Char(string='Số điện thoại', tracking=True)
    email = fields.Char(string='Email', tracking=True)
    address = fields.Text(string='Địa chỉ')
    license_number = fields.Char(string='Số chứng chỉ hành nghề', required=True, tracking=True)
    experience_years = fields.Integer(string='Số năm kinh nghiệm')
    consultation_fee = fields.Float(string='Phí khám bệnh')
    available_days = fields.Selection([
        ('monday', 'Thứ 2'),
        ('tuesday', 'Thứ 3'),
        ('wednesday', 'Thứ 4'),
        ('thursday', 'Thứ 5'),
        ('friday', 'Thứ 6'),
        ('saturday', 'Thứ 7'),
        ('sunday', 'Chủ nhật'),
        ('monday,tuesday', 'Thứ 2-3'),
        ('monday,tuesday,wednesday', 'Thứ 2-4'),
        ('monday,tuesday,wednesday,thursday', 'Thứ 2-5'),
        ('monday,tuesday,wednesday,thursday,friday', 'Thứ 2-6'),
        ('monday,tuesday,wednesday,thursday,friday,saturday', 'Thứ 2-7'),
        ('monday,tuesday,wednesday,thursday,friday,saturday,sunday', 'Cả tuần')
    ], string='Ngày làm việc')
    working_hours_start = fields.Float(string='Giờ bắt đầu làm việc')
    working_hours_end = fields.Float(string='Giờ kết thúc làm việc')
    notes = fields.Text(string='Ghi chú')
    state = fields.Selection([
        ('draft', 'Nháp'),
        ('active', 'Hoạt động'),
        ('inactive', 'Không hoạt động')
    ], string='Trạng thái', default='draft', tracking=True)
    
    appointment_ids = fields.One2many('hospital.appointment', 'doctor_id', string='Lịch hẹn')
    appointment_count = fields.Integer(string='Số lịch hẹn', compute='_compute_appointment_count')
    
#các phương thức như _compute_appointment_count, create, action_activate, action_inactivate, action_draft
    @api.depends('appointment_ids')
    def _compute_appointment_count(self):
        for record in self:
            record.appointment_count = len(record.appointment_ids)

    @api.model
    def create(self, vals):
        if vals.get('doctor_id', _('New')) == _('New'):
            vals['doctor_id'] = self.env['ir.sequence'].next_by_code('hospital.doctor') or _('New')
        return super(HospitalDoctor, self).create(vals)

    def action_activate(self):
        self.state = 'active'

    def action_inactivate(self):
        self.state = 'inactive'

    def action_draft(self):
        self.state = 'draft'

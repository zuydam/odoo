# -*- coding: utf-8 -*-

from odoo import models, fields, api, _


class HospitalMedicalService(models.Model):
    _name = 'hospital.medical_service'
    _description = 'Dịch vụ kỹ thuật y tế'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Tên dịch vụ', required=True, tracking=True)
    service_id = fields.Char(string='Mã dịch vụ', required=True, copy=False, readonly=True,
                            default=lambda self: _('New'))
    patient_id = fields.Many2one('hospital.patient', string='Bệnh nhân', required=True, tracking=True)
    service_name = fields.Char(string='Tên dịch vụ', required=True, tracking=True)
    service_type = fields.Selection([
        ('imaging', 'Chẩn đoán hình ảnh'),
        ('laboratory', 'Xét nghiệm'),
        ('pathology', 'Giải phẫu bệnh'),
        ('cardiology', 'Tim mạch'),
        ('neurology', 'Thần kinh'),
        ('surgery', 'Phẫu thuật'),
        ('therapy', 'Vật lý trị liệu'),
        ('other', 'Khác')
    ], string='Loại dịch vụ', required=True, tracking=True)
    service_date = fields.Datetime(string='Ngày thực hiện', required=True, tracking=True)
    doctor_id = fields.Many2one('hospital.doctor', string='Bác sĩ chỉ định', tracking=True)
    technician = fields.Char(string='Kỹ thuật viên thực hiện')
    result = fields.Text(string='Kết quả')
    interpretation = fields.Text(string='Nhận định')
    recommendation = fields.Text(string='Khuyến nghị')
    cost = fields.Float(string='Chi phí')
    insurance_coverage = fields.Selection([
        ('covered', 'BHYT chi trả'),
        ('self_paid', 'Tự chi trả'),
        ('mixed', 'Hỗn hợp')
    ], string='Chi trả', default='covered', tracking=True)
    notes = fields.Text(string='Ghi chú')
    state = fields.Selection([
        ('ordered', 'Đã chỉ định'),
        ('in_progress', 'Đang thực hiện'),
        ('completed', 'Hoàn thành'),
        ('cancelled', 'Hủy')
    ], string='Trạng thái', default='ordered', tracking=True)

    @api.model
    def create(self, vals):
        if vals.get('service_id', _('New')) == _('New'):
            vals['service_id'] = self.env['ir.sequence'].next_by_code('hospital.medical_service') or _('New')
        return super(HospitalMedicalService, self).create(vals)

    def action_start(self):
        self.state = 'in_progress'

    def action_complete(self):
        self.state = 'completed'

    def action_cancel(self):
        self.state = 'cancelled'


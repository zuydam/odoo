# -*- coding: utf-8 -*-

from odoo import models, fields, api, _


class HospitalMedication(models.Model):
    _name = 'hospital.medication'
    _description = 'Thuốc đã sử dụng'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Tên thuốc', required=True, tracking=True)
    medication_id = fields.Char(string='Mã thuốc', required=True, copy=False, readonly=True,
                               default=lambda self: _('New'))
    patient_id = fields.Many2one('hospital.patient', string='Bệnh nhân', required=True, tracking=True)
    drug_name = fields.Char(string='Tên thuốc', required=True, tracking=True)
    generic_name = fields.Char(string='Tên gốc')
    dosage = fields.Char(string='Liều lượng', required=True)
    unit = fields.Char(string='Đơn vị', required=True)
    quantity = fields.Float(string='Số lượng', required=True, tracking=True)
    frequency = fields.Char(string='Tần suất sử dụng')
    duration = fields.Char(string='Thời gian sử dụng')
    route = fields.Selection([
        ('oral', 'Đường uống'),
        ('injection', 'Tiêm'),
        ('iv', 'Truyền tĩnh mạch'),
        ('topical', 'Bôi ngoài'),
        ('inhalation', 'Hít'),
        ('other', 'Khác')
    ], string='Đường dùng', required=True)
    start_date = fields.Datetime(string='Ngày bắt đầu', tracking=True)
    end_date = fields.Datetime(string='Ngày kết thúc')
    insurance_coverage = fields.Selection([
        ('covered', 'BHYT chi trả'),
        ('self_paid', 'Tự chi trả'),
        ('mixed', 'Hỗn hợp')
    ], string='Chi trả', default='covered', tracking=True)
    side_effects = fields.Text(string='Tác dụng phụ')
    effectiveness = fields.Selection([
        ('excellent', 'Rất tốt'),
        ('good', 'Tốt'),
        ('fair', 'Khá'),
        ('poor', 'Kém'),
        ('adverse', 'Có tác dụng phụ')
    ], string='Hiệu quả')
    notes = fields.Text(string='Ghi chú')
    state = fields.Selection([
        ('prescribed', 'Đã kê đơn'),
        ('dispensed', 'Đã cấp phát'),
        ('administered', 'Đã sử dụng'),
        ('completed', 'Hoàn thành'),
        ('cancelled', 'Hủy')
    ], string='Trạng thái', default='prescribed', tracking=True)

    @api.model
    def create(self, vals):
        if vals.get('medication_id', _('New')) == _('New'):
            vals['medication_id'] = self.env['ir.sequence'].next_by_code('hospital.medication') or _('New')
        return super(HospitalMedication, self).create(vals)

    def action_dispense(self):
        self.state = 'dispensed'

    def action_administer(self):
        self.state = 'administered'

    def action_complete(self):
        self.state = 'completed'

    def action_cancel(self):
        self.state = 'cancelled'


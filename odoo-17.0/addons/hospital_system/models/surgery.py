# -*- coding: utf-8 -*-

from odoo import models, fields, api, _


class HospitalSurgery(models.Model):
    _name = 'hospital.surgery'
    _description = 'Phẫu thuật/Thủ thuật'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Tên phẫu thuật/thủ thuật', required=True, tracking=True)
    surgery_id = fields.Char(string='Mã phẫu thuật', required=True, copy=False, readonly=True,
                            default=lambda self: _('New'))
    patient_id = fields.Many2one('hospital.patient', string='Bệnh nhân', required=True, tracking=True)
    doctor_id = fields.Many2one('hospital.doctor', string='Bác sĩ thực hiện', required=True, tracking=True)
    surgery_date = fields.Datetime(string='Ngày giờ thực hiện', required=True, tracking=True)
    surgery_duration = fields.Float(string='Thời gian (phút)')
    icd9_code = fields.Char(string='Mã ICD-9-CM', tracking=True)
    surgery_type = fields.Selection([
        ('surgery', 'Phẫu thuật'),
        ('procedure', 'Thủ thuật'),
        ('endoscopy', 'Nội soi'),
        ('intervention', 'Can thiệp')
    ], string='Loại', required=True, tracking=True)
    anesthesia_type = fields.Selection([
        ('general', 'Gây mê toàn thân'),
        ('regional', 'Gây tê vùng'),
        ('local', 'Gây tê tại chỗ'),
        ('none', 'Không gây mê')
    ], string='Loại gây mê')
    insurance_coverage = fields.Selection([
        ('covered', 'BHYT chi trả'),
        ('self_paid', 'Tự chi trả'),
        ('mixed', 'Hỗn hợp')
    ], string='Chi trả', default='covered', tracking=True)
    complications = fields.Text(string='Biến chứng')
    notes = fields.Text(string='Ghi chú')
    state = fields.Selection([
        ('planned', 'Dự kiến'),
        ('in_progress', 'Đang thực hiện'),
        ('completed', 'Hoàn thành'),
        ('cancelled', 'Hủy')
    ], string='Trạng thái', default='planned', tracking=True)

    @api.model
    def create(self, vals):
        if vals.get('surgery_id', _('New')) == _('New'):
            vals['surgery_id'] = self.env['ir.sequence'].next_by_code('hospital.surgery') or _('New')
        return super(HospitalSurgery, self).create(vals)

    def action_start(self):
        self.state = 'in_progress'

    def action_complete(self):
        self.state = 'completed'

    def action_cancel(self):
        self.state = 'cancelled'


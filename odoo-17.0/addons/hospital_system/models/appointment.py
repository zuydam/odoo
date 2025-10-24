# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from datetime import datetime, timedelta


class HospitalAppointment(models.Model):
    _name = 'hospital.appointment'
    _description = 'Lịch hẹn khám bệnh'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'appointment_date desc'

    name = fields.Char(string='Mã lịch hẹn', required=True, copy=False, readonly=True,
                      default=lambda self: _('New'))
    patient_id = fields.Many2one('hospital.patient', string='Bệnh nhân', required=True, tracking=True)
    doctor_id = fields.Many2one('hospital.doctor', string='Bác sĩ', required=True, tracking=True)
    appointment_date = fields.Datetime(string='Ngày giờ hẹn', required=True, tracking=True)
    appointment_end_date = fields.Datetime(string='Ngày giờ kết thúc', compute='_compute_appointment_end_date', store=True)
    duration = fields.Float(string='Thời gian khám (phút)', default=30.0)
    reason = fields.Text(string='Lý do khám', required=True)
    symptoms = fields.Text(string='Triệu chứng')
    diagnosis = fields.Text(string='Chẩn đoán')
    prescription = fields.Text(string='Đơn thuốc')
    notes = fields.Text(string='Ghi chú')
    consultation_fee = fields.Float(string='Phí khám', related='doctor_id.consultation_fee')
    priority = fields.Selection([
        ('0', 'Bình thường'),
        ('1', 'Cao'),
        ('2', 'Khẩn cấp')
    ], string='Độ ưu tiên', default='0', tracking=True)
    state = fields.Selection([
        ('draft', 'Nháp'),
        ('confirmed', 'Xác nhận'),
        ('in_progress', 'Đang khám'),
        ('done', 'Hoàn thành'),
        ('cancelled', 'Hủy')
    ], string='Trạng thái', default='draft', tracking=True)
    
    # Thông tin bệnh nhân
    patient_name = fields.Char(string='Tên bệnh nhân', related='patient_id.name', store=True)
    patient_phone = fields.Char(string='SĐT bệnh nhân', related='patient_id.phone', store=True)
    patient_age = fields.Integer(string='Tuổi bệnh nhân', related='patient_id.age', store=True)
    
    # Thông tin bác sĩ
    doctor_name = fields.Char(string='Tên bác sĩ', related='doctor_id.name', store=True)
    doctor_specialization = fields.Char(string='Chuyên khoa', related='doctor_id.specialization', store=True)

    @api.depends('appointment_date', 'duration')
    def _compute_appointment_end_date(self):
        for record in self:
            if record.appointment_date and record.duration:
                record.appointment_end_date = record.appointment_date + timedelta(minutes=record.duration)
            else:
                record.appointment_end_date = False

    @api.model
    def create(self, vals):
        if vals.get('name', _('New')) == _('New'):
            vals['name'] = self.env['ir.sequence'].next_by_code('hospital.appointment') or _('New')
        return super(HospitalAppointment, self).create(vals)

    def action_confirm(self):
        self.state = 'confirmed'

    def action_start_consultation(self):
        self.state = 'in_progress'

    def action_done(self):
        self.state = 'done'

    def action_cancel(self):
        self.state = 'cancelled'

    def action_draft(self):
        self.state = 'draft'

    @api.onchange('patient_id')
    def _onchange_patient_id(self):
        if self.patient_id:
            self.patient_name = self.patient_id.name
            self.patient_phone = self.patient_id.phone
            self.patient_age = self.patient_id.age

    @api.onchange('doctor_id')
    def _onchange_doctor_id(self):
        if self.doctor_id:
            self.doctor_name = self.doctor_id.name
            self.doctor_specialization = self.doctor_id.specialization
            self.consultation_fee = self.doctor_id.consultation_fee

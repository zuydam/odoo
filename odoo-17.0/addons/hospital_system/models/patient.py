# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError


class HospitalPatient(models.Model):
    _name = 'hospital.patient'
    _description = 'Bệnh nhân'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    # Thông tin cơ bản
    name = fields.Char(string='Họ và tên', required=True, tracking=True)
    patient_id = fields.Char(string='Mã bệnh nhân', required=True, copy=False, readonly=True, 
                            default=lambda self: _('New'))
    date_of_birth = fields.Date(string='Ngày sinh', required=True, tracking=True)
    age = fields.Integer(string='Tuổi', compute='_compute_age', store=True)
    gender = fields.Selection([
        ('male', 'Nam'),
        ('female', 'Nữ'),
        ('other', 'Khác')
    ], string='Giới tính', required=True, tracking=True)
    
    # Thông tin dân cư
    ethnicity = fields.Char(string='Dân tộc', tracking=True)
    occupation = fields.Char(string='Nghề nghiệp', tracking=True)
    personal_id = fields.Char(string='Số định danh cá nhân (CCCD)', tracking=True)
    insurance_id = fields.Char(string='Số thẻ BHYT', tracking=True)
    
    # Thông tin địa chỉ
    permanent_address = fields.Text(string='Nơi thường trú', required=True, tracking=True)
    current_address = fields.Text(string='Nơi ở hiện nay', tracking=True)
    phone = fields.Char(string='Số điện thoại', tracking=True)
    email = fields.Char(string='Email')
    emergency_contact = fields.Char(string='Liên hệ khẩn cấp')
    emergency_phone = fields.Char(string='SĐT liên hệ khẩn cấp')
    
    # Thông tin y tế cơ bản
    blood_group = fields.Selection([
        ('A+', 'A+'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B-', 'B-'),
        ('AB+', 'AB+'),
        ('AB-', 'AB-'),
        ('O+', 'O+'),
        ('O-', 'O-')
    ], string='Nhóm máu')
    
    # Thông tin nhập viện, xuất viện
    admission_date = fields.Datetime(string='Ngày giờ nhập viện', tracking=True)
    discharge_date = fields.Datetime(string='Ngày giờ ra viện', tracking=True)
    discharge_status = fields.Selection([
        ('recovered', 'Khỏi bệnh'),
        ('improved', 'Cải thiện'),
        ('stable', 'Ổn định'),
        ('transferred', 'Chuyển viện'),
        ('deceased', 'Tử vong'),
        ('left_ama', 'Xin về tự ý')
    ], string='Tình trạng ra viện', tracking=True)
    treatment_result = fields.Selection([
        ('cured', 'Khỏi hoàn toàn'),
        ('improved', 'Cải thiện'),
        ('stable', 'Ổn định'),
        ('deteriorated', 'Xấu đi'),
        ('deceased', 'Tử vong')
    ], string='Kết quả điều trị', tracking=True)
    child_weight = fields.Float(string='Cân nặng trẻ em (kg)')
    icu_days = fields.Integer(string='Số ngày giường hồi sức cấp cứu/HSTC')
    transferred_from = fields.Char(string='Cơ sở chuyển đến')
    transferred_to = fields.Char(string='Cơ sở chuyển đi')
    
    # Thông tin phẫu thuật, thủ thuật
    surgery_procedures = fields.One2many('hospital.surgery', 'patient_id', string='Phẫu thuật/Thủ thuật')
    
    # Chẩn đoán ICD-10
    primary_diagnosis = fields.Char(string='Bệnh chính (ICD-10)', tracking=True)
    primary_diagnosis_code = fields.Char(string='Mã bệnh chính')
    complications = fields.Text(string='Biến chứng (ICD-10)')
    comorbidities = fields.Text(string='Bệnh kèm theo (ICD-10)')
    cause_of_death = fields.Text(string='Nguyên nhân tử vong chính')
    
    # Tiền sử bệnh
    medical_history = fields.Text(string='Tiền sử bệnh')
    allergies = fields.Text(string='Dị ứng')
    chronic_diseases = fields.Text(string='Bệnh mạn tính')
    surgical_history = fields.Text(string='Tiền sử phẫu thuật')
    obstetric_history = fields.Text(string='Tiền sử sản khoa')
    implanted_devices = fields.Text(string='Thiết bị cấy ghép nhân tạo')
    
    # Tình trạng lúc vào viện
    admission_condition = fields.Text(string='Tình trạng lúc vào viện')
    clinical_course = fields.Text(string='Diễn biến lâm sàng trong quá trình điều trị')
    discharge_condition = fields.Text(string='Tình trạng khi ra viện')
    
    # Kết quả cận lâm sàng
    lab_results = fields.Text(string='Kết quả cận lâm sàng')
    clinical_indicators = fields.Text(string='Chỉ số theo dõi có giá trị')
    
    # Phương pháp điều trị
    treatment_methods = fields.Text(string='Phương pháp điều trị đã thực hiện')
    internal_medicine = fields.Text(string='Điều trị nội khoa')
    surgery_treatment = fields.Text(string='Điều trị ngoại khoa')
    rehabilitation = fields.Text(string='Phục hồi chức năng')
    traditional_medicine = fields.Text(string='Y học cổ truyền')
    
    # Kế hoạch điều trị tiếp theo
    follow_up_plan = fields.Text(string='Kế hoạch điều trị tiếp theo')
    outpatient_prescription = fields.Text(string='Đơn thuốc ngoại trú')
    doctor_advice = fields.Text(string='Lời dặn của bác sĩ')
    follow_up_appointment = fields.Datetime(string='Lịch hẹn tái khám')
    
    # Thông tin liên hệ
    treating_doctor_contact = fields.Char(string='Liên hệ bác sĩ điều trị')
    hospital_contact = fields.Char(string='Liên hệ cơ sở y tế')
    
    # Thuốc và dịch vụ
    medications = fields.One2many('hospital.medication', 'patient_id', string='Thuốc đã sử dụng')
    medical_services = fields.One2many('hospital.medical_service', 'patient_id', string='Dịch vụ kỹ thuật')
    
    notes = fields.Text(string='Ghi chú')
    state = fields.Selection([
        ('draft', 'Nháp'),
        ('admitted', 'Đã nhập viện'),
        ('in_treatment', 'Đang điều trị'),
        ('discharged', 'Đã xuất viện'),
        ('transferred', 'Chuyển viện'),
        ('deceased', 'Tử vong')
    ], string='Trạng thái', default='draft', tracking=True)
    
    appointment_ids = fields.One2many('hospital.appointment', 'patient_id', string='Lịch hẹn')
    appointment_count = fields.Integer(string='Số lịch hẹn', compute='_compute_appointment_count')

    @api.depends('date_of_birth')
    def _compute_age(self):
        for record in self:
            if record.date_of_birth:
                today = fields.Date.today()
                record.age = today.year - record.date_of_birth.year - ((today.month, today.day) < (record.date_of_birth.month, record.date_of_birth.day))
            else:
                record.age = 0

    @api.depends('appointment_ids')
    def _compute_appointment_count(self):
        for record in self:
            record.appointment_count = len(record.appointment_ids)

    @api.model
    def create(self, vals):
        if vals.get('patient_id', _('New')) == _('New'):
            vals['patient_id'] = self.env['ir.sequence'].next_by_code('hospital.patient') or _('New')
        return super(HospitalPatient, self).create(vals)

    def action_admit(self):
        self.state = 'admitted'
        if not self.admission_date:
            self.admission_date = fields.Datetime.now()

    def action_start_treatment(self):
        self.state = 'in_treatment'

    def action_discharge(self):
        self.state = 'discharged'
        if not self.discharge_date:
            self.discharge_date = fields.Datetime.now()

    def action_transfer(self):
        self.state = 'transferred'

    def action_deceased(self):
        self.state = 'deceased'

    def action_draft(self):
        self.state = 'draft'

    def action_delete(self):
        """Xóa bệnh nhân với xác nhận"""
        return {
            'type': 'ir.actions.act_window',
            'name': 'Xác nhận xóa bệnh nhân',
            'res_model': 'hospital.patient.delete.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_patient_id': self.id}
        }

    def unlink(self):
        """Override unlink để kiểm tra quyền xóa"""
        for record in self:
            if record.state in ['admitted', 'in_treatment']:
                raise UserError(_('Không thể xóa bệnh nhân đang trong quá trình điều trị!'))
        return super(HospitalPatient, self).unlink()

    def action_archive(self):
        """Lưu trữ bệnh nhân thay vì xóa"""
        self.active = False
        return True

    def action_unarchive(self):
        """Khôi phục bệnh nhân từ lưu trữ"""
        self.active = True
        return True

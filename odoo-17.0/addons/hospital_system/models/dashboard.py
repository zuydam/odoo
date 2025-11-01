# -*- coding: utf-8 -*-

from odoo import models, fields, api, _


class HospitalDashboard(models.Model):
    _name = 'hospital.dashboard'
    _description = 'Bảng điều khiển bệnh viện'
    _auto = True
    _rec_name = 'id'
    
    name = fields.Char(string='Name', default='Dashboard', readonly=True)

    @api.model
    def _get_or_create_dashboard(self):
        """Lấy hoặc tạo dashboard record"""
        dashboard = self.search([], limit=1)
        if not dashboard:
            dashboard = self.create({'name': 'Dashboard'})
        return dashboard

    @api.model
    def get_dashboard_action(self):
        """Lấy action để hiển thị dashboard, tự động tạo record nếu chưa có"""
        dashboard = self._get_or_create_dashboard()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Bảng điều khiển',
            'res_model': 'hospital.dashboard',
            'res_id': dashboard.id,
            'view_mode': 'form',
            'target': 'current',
            'context': {'create': False},
        }

    # Thống kê bệnh nhân
    total_patients = fields.Integer(string='Tổng số bệnh nhân', readonly=True, compute='_compute_dashboard_data', store=False)
    admitted_patients = fields.Integer(string='Bệnh nhân nội trú', readonly=True, compute='_compute_dashboard_data', store=False)
    discharged_patients = fields.Integer(string='Bệnh nhân đã xuất viện', readonly=True, compute='_compute_dashboard_data', store=False)
    in_treatment_patients = fields.Integer(string='Bệnh nhân đang điều trị', readonly=True, compute='_compute_dashboard_data', store=False)

    # Thống kê bác sĩ
    total_doctors = fields.Integer(string='Tổng số bác sĩ', readonly=True, compute='_compute_dashboard_data', store=False)
    active_doctors = fields.Integer(string='Bác sĩ đang hoạt động', readonly=True, compute='_compute_dashboard_data', store=False)

    # Thống kê lịch hẹn
    total_appointments = fields.Integer(string='Tổng số lịch hẹn', readonly=True, compute='_compute_dashboard_data', store=False)
    today_appointments = fields.Integer(string='Lịch hẹn hôm nay', readonly=True, compute='_compute_dashboard_data', store=False)
    pending_appointments = fields.Integer(string='Lịch hẹn chờ xử lý', readonly=True, compute='_compute_dashboard_data', store=False)

    # Thống kê phẫu thuật
    total_surgeries = fields.Integer(string='Tổng số phẫu thuật', readonly=True, compute='_compute_dashboard_data', store=False)
    planned_surgeries = fields.Integer(string='Phẫu thuật đã lên kế hoạch', readonly=True, compute='_compute_dashboard_data', store=False)
    completed_surgeries = fields.Integer(string='Phẫu thuật đã hoàn thành', readonly=True, compute='_compute_dashboard_data', store=False)

    # Thống kê thuốc
    total_medications = fields.Integer(string='Tổng số loại thuốc', readonly=True, compute='_compute_dashboard_data', store=False)
    total_services = fields.Integer(string='Tổng số dịch vụ', readonly=True, compute='_compute_dashboard_data', store=False)

    @api.depends()
    def _compute_dashboard_data(self):
        """Tính toán dữ liệu dashboard cho tất cả records"""
        data = self.get_dashboard_data()
        for record in self:
            record.total_patients = data['total_patients']
            record.admitted_patients = data['admitted_patients']
            record.discharged_patients = data['discharged_patients']
            record.in_treatment_patients = data['in_treatment_patients']
            record.total_doctors = data['total_doctors']
            record.active_doctors = data['active_doctors']
            record.total_appointments = data['total_appointments']
            record.today_appointments = data['today_appointments']
            record.pending_appointments = data['pending_appointments']
            record.total_surgeries = data['total_surgeries']
            record.planned_surgeries = data['planned_surgeries']
            record.completed_surgeries = data['completed_surgeries']
            record.total_medications = data['total_medications']
            record.total_services = data['total_services']


    @api.model
    def get_dashboard_data(self):
        """Lấy dữ liệu thống kê cho dashboard"""
        # Thống kê bệnh nhân
        patients = self.env['hospital.patient']
        total_patients = patients.search_count([])
        admitted_patients = patients.search_count([('state', '=', 'admitted')])
        discharged_patients = patients.search_count([('state', '=', 'discharged')])
        in_treatment_patients = patients.search_count([('state', '=', 'in_treatment')])

        # Thống kê bác sĩ
        doctors = self.env['hospital.doctor']
        total_doctors = doctors.search_count([])
        active_doctors = doctors.search_count([('state', '=', 'active')])

        # Thống kê lịch hẹn
        appointments = self.env['hospital.appointment']
        total_appointments = appointments.search_count([])
        today_appointments = appointments.search_count([
            ('appointment_date', '=', fields.Date.today())
        ])
        pending_appointments = appointments.search_count([('state', '=', 'draft')])

        # Thống kê phẫu thuật
        surgeries = self.env['hospital.surgery']
        total_surgeries = surgeries.search_count([])
        planned_surgeries = surgeries.search_count([('state', '=', 'planned')])
        completed_surgeries = surgeries.search_count([('state', '=', 'completed')])

        # Thống kê thuốc và dịch vụ
        medications = self.env['hospital.medication']
        services = self.env['hospital.medical_service']
        total_medications = medications.search_count([])
        total_services = services.search_count([])

        return {
            'total_patients': total_patients,
            'admitted_patients': admitted_patients,
            'discharged_patients': discharged_patients,
            'in_treatment_patients': in_treatment_patients,
            'total_doctors': total_doctors,
            'active_doctors': active_doctors,
            'total_appointments': total_appointments,
            'today_appointments': today_appointments,
            'pending_appointments': pending_appointments,
            'total_surgeries': total_surgeries,
            'planned_surgeries': planned_surgeries,
            'completed_surgeries': completed_surgeries,
            'total_medications': total_medications,
            'total_services': total_services,
        }





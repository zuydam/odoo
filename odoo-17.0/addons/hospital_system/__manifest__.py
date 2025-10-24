# -*- coding: utf-8 -*-
{
    'name': 'Hospital Management System',
    'version': '17.0.1.0.0',
    'category': 'Healthcare',
    'summary': 'Hệ thống quản lý bệnh viện',
    'description': """
        Module quản lý bệnh viện bao gồm:
        - Quản lý bệnh nhân
        - Quản lý bác sĩ
        - Quản lý phòng khám
        - Quản lý lịch hẹn
        - Quản lý hồ sơ bệnh án
    """,
    'author': 'Duy Student',
    'website': 'https://www.ptit.edu.vn',
    'depends': ['base', 'mail'],
    'data': [
        'data/sequence_data.xml',
        'security/ir.model.access.csv',
        'views/appointment_views.xml',
        'views/patient_views.xml',
        'views/doctor_views.xml',
        'views/surgery_views.xml',
        'views/medication_views.xml',
        'views/medical_service_views.xml',
        'views/hospital_menu.xml',
    ],
    'demo': [],
    'installable': True,
    'auto_install': False,
    'application': True,
    'license': 'LGPL-3',
}

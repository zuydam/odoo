# -*- coding: utf-8 -*-
{
    'name': 'Hospital Management System',
    'version': '17.0.1.0.11',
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
    'website': 'https://hvpnvn.edu.vn',
    'depends': ['base', 'web', 'mail'],
    'data': [
        'data/sequence_data.xml',
        'security/ir.model.access.csv',
        'views/appointment_views.xml',
        'views/patient_views.xml',
        'views/doctor_views.xml',
        'views/medication_views.xml',
        'views/medical_service_views.xml',
        'views/surgery_views.xml',
        'views/patient_delete_wizard_views.xml',
        'views/dashboard_views.xml',
        'views/hospital_menu.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'hospital_system/static/src/css/hospital_custom.css',
        ],
        'web.assets_frontend': [
            'hospital_system/static/src/css/hospital_custom.css',
        ],
    },
    'demo': [],
    'installable': True,
    'auto_install': False,
    'application': True,
    'license': 'LGPL-3',
}

{
    'name': 'Human Management',
    'version': '1.0',
    'summary': 'Module demo kế thừa trong odoo',
    'depends': ['base'],
    'license': 'LGPL-3',
    'data': [
        'security/ir.model.access.csv',
        'views/human_view.xml',
        'views/super_human_view.xml',
        'views/customer_view.xml',
    ],
    'installable': True,
    'application': True,
}
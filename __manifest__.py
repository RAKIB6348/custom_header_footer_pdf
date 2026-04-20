{
    'name': 'Custom Header Footer PDF',
    'version': '17.0.1.0.0',          # Format: odoo_version.major.minor.patch.fix
    'summary': 'Custom Header and Footer for QWeb PDF Reports',
    'description': """
        This module adds a custom header and footer to QWeb PDF reports.
        Features:
        - Custom company header with logo
        - Custom footer with page numbers
        - Custom paper format
    """,
    'category': 'Technical',           # e.g. Technical, Accounting, Sales, etc.
    'author': 'Rakib Hasan',
    'website': 'https://www.yourwebsite.com',
    'license': 'LGPL-3',              # LGPL-3 | OPL-1 | AGPL-3

    'depends': ['sale', 'sale_management'],

    'data': [
        'reports/sale_report_action.xml',
        'reports/sale_report_template.xml'
    ],

    'installable': True,
    'auto_install': False,
    'application': True,              # True only if this is a standalone app
}
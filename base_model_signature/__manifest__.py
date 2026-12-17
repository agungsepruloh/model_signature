# -*- coding: utf-8 -*-
{
    'name': "Base Module Signature",

    'summary': """
        This module helps users to manage signature for each models.
    """,

    'description': """
        This module helps users to manage signature for each models.
    """,

    'author': "Agung Sepruloh",
    'website': "https://github.com/agungsepruloh",
    'maintainers': ['agungsepruloh'],
    'license': 'AGPL-3',

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/17.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Extra Tools',
    'version': '17.0.1.0.0',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [],

    # only loaded in demonstration mode
    'demo': [
        'demo/demo_data.xml',
    ],

    'images': ['static/description/banner.gif'],
    'application': True,
}


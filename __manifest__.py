{
    'name': 'sid_sale_order_carrier_id',
    'version': '1.0',
    'category': 'Sales',
    'license': 'AGPL-3',
    'summary': 'Campos en vista form del carrier_id',
    'description': 'Vistas varias',
    'author': 'oscarsidsa81',
    'depends': ['sale_management', 'delivery', 'sid_sale_contact_fields_and_domains'],
    'data': [
        'views/sid_sale_order_carrier_id.xml'
    ],
    'installable': True,
    'auto_install': True,
    'application': False,
}
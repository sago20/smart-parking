# -*- coding: utf-8 -*-
{
    'name': 'Smart Parking',
    'version': '1.0.0',
    'category': 'IoT',
    'summary': 'Sistema de gestión inteligente de estacionamiento',
    'description': """
        Smart Parking System
        ====================
        Sistema inteligente de gestión de estacionamiento con:
        - 3 pisos con 20 espacios cada uno (60 espacios totales)
        - Visualización en 2D de disponibilidad de espacios
        - Simulación de sensores IoT
        - Seguimiento de vehículos y tiempo de estacionamiento
        - Dashboard con estadísticas en tiempo real
    """,
    'author': 'Smart Parking Team',
    'depends': ['base', 'web'],
    'data': [
        'security/ir.model.access.csv',
        'data/parking_spot_data.xml',
        'data/demo_data.xml',
        'views/parking_actions.xml',
        'views/parking_spot_views.xml',
        'views/parking_vehicle_views.xml',
        'views/parking_dashboard_views.xml',
        'views/parking_dashboard_template.xml',
        'views/menu_views.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'smart_parking/static/src/css/parking_dashboard.css',
            'smart_parking/static/src/js/parking_dashboard.js',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}

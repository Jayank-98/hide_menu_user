# -*- coding: utf-8 -*-
#############################################################################
#
#    Author: Jayank M Aghara
#    GitHub: https://github.com/Jayank-98
#
#    This program is free software: you can redistribute it and/or modify
#    it under the terms of the GNU LESSER GENERAL PUBLIC LICENSE (LGPL v3).
#
#    It is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty
#    of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
#    See the GNU LESSER GENERAL PUBLIC LICENSE for more details.
#
#    You should have received a copy of the GNU LESSER GENERAL PUBLIC LICENSE
#    (LGPL v3) along with this program.
#    If not, see <http://www.gnu.org/licenses/>.
#
#############################################################################

{
    'name': 'Hide Menu User Wise',
    'version': '17.0.1.0.0',
    'category': 'Tools',
    'summary': 'Hide any menu item based on user settings',
    'description': """
        This module allows administrators to hide or restrict 
        menu items on a per-user basis in Odoo.

        Features:
        - Hide menus user-wise
        - Easy configuration from User form
        - Lightweight and simple to use
    """,
    'author': 'Jayank M Aghara',
    'maintainer': 'Jayank M Aghara',
    'website': 'https://github.com/Jayank-98/hide_menu_user',
    'depends': ['base'],
    'data': [
        'views/res_users_views.xml',
        'views/ir_menu_views.xml',
    ],
    'images': ['static/description/banner.jpg'],
    'license': 'LGPL-3',
    'installable': True,
    'application': False,
    'auto_install': False,
}

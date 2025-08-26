# -*- coding: utf-8 -*-
from odoo import models, fields, api


class IrUiMenu(models.Model):
    """
        Extension of ir.ui.menu to support per-user restrictions.
        Defines which users cannot access specific menus.
    """
    _inherit = 'ir.ui.menu'

    restrict_user_ids = fields.Many2many(
        'res.users', string="Restricted Users",
        help='Users restricted from accessing this menu.')

    @api.returns('self')
    def _filter_visible_menus(self):
        """
            Override to filter out menus restricted for the current user.

            - Allows system administrators to see all menus.
            - For other users, hides menus where the user is in restrict_user_ids.
        """
        menus = super(IrUiMenu, self)._filter_visible_menus()

        if self.env.user.has_group('base.group_system'):
            return menus

        return menus.filtered(
            lambda m: self.env.user not in m.restrict_user_ids)

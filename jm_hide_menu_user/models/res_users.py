# -*- coding: utf-8 -*-
from odoo import fields, models, api


class ResUsers(models.Model):
    """
        Extension of res.users model to allow menu restriction per user.
        Provides functionality to hide menu items for selected users.
    """
    _inherit = 'res.users'

    def write(self, vals):
        """
            Override write to synchronize menu restrictions.

            - Tracks old hidden menus.
            - Adds new restrictions for menus selected in hide_menu_ids.
            - Removes restrictions from menus no longer selected.
        """
        old_hide_menu_map = {record.id: record.hide_menu_ids for record in self}
        res = super(ResUsers, self).write(vals)
        for record in self:
            old_hide_menu_ids = old_hide_menu_map.get(
                record.id, self.env['ir.ui.menu']
            )

            for menu in record.hide_menu_ids:
                menu.sudo().write({'restrict_user_ids': [(4, record.id)]})

            removed_menus = old_hide_menu_ids - record.hide_menu_ids
            for menu in removed_menus:
                menu.sudo().write({'restrict_user_ids': [(3, record.id)]})
        return res

    def _get_is_admin(self):
        """
            Compute method to check if the user is the system administrator.
            Sets is_admin to True only for base.user_admin.
        """
        for rec in self:
            rec.is_admin = False
            if rec.id == self.env.ref('base.user_admin').id:
                rec.is_admin = True

    hide_menu_ids = fields.Many2many(
        'ir.ui.menu', string="Hidden Menu",
        store=True, help='Select menu items that need to '
                         'be hidden to this user.')
    is_admin = fields.Boolean(compute='_get_is_admin', string="Is Admin",
                              help='Check if the user is an admin.')

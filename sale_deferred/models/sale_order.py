from odoo import models, fields
from datetime import date


class SaleOrder(models.Model):
    _inherit = "sale.order"

    deferred = fields.Boolean(string="Deferred")
    deferred_payment_date = fields.Date(string="Deferred Payment Date")

    def action_check_overdue_deferred(self):
        """Check all overdue deferred orders and show notification"""
        today = date.today()
        overdue_orders = self.search([
            ('deferred', '=', True),
            ('deferred_payment_date', '<', today)
        ])

        if overdue_orders:
            orders_list = ", ".join(overdue_orders.mapped('name'))
            message = f"⚠️ Overdue Deferred Orders: {orders_list}"
        else:
            message = "✅ No overdue deferred orders found."

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Deferred Orders Check',
                'message': message,
                'type': 'warning' if overdue_orders else 'success',
                'sticky': True,
            }
        }

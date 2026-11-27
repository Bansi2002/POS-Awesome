import frappe
from erpnext.accounts.doctype.bank_clearance.bank_clearance import BankClearance


class CustomBankClearance(BankClearance):
    @frappe.whitelist()
    def get_payment_entries(self):
        # Let the standard ERPNext logic (re)build self.payment_entries first.
        super().get_payment_entries()

        # Then enrich each Journal Entry row with the Cost Center taken from the
        # Journal Entry line that matches this Bank Clearance's bank account.
        for row in self.payment_entries:
            if row.payment_document == "Journal Entry" and row.payment_entry:
                cost_center = frappe.db.get_value(
                    "Journal Entry Account",
                    {"parent": row.payment_entry, "account": self.account},
                    "cost_center",
                    order_by="idx asc",
                )
                row.custom_cost_center = cost_center
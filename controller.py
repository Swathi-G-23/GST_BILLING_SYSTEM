class InvoiceController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

    def calculate_taxes(self, hsn, quantity, price):
        invoice_total = quantity * price   # step 1: bill total

        if hsn == "24022030":
            cgst_rate, sgst_rate, cess_rate, add_cess_qty = 14, 14, 5, 2076
        elif hsn == "24022040":
            cgst_rate, sgst_rate, cess_rate, add_cess_qty = 14, 14, 5, 2747
        elif hsn == "24022090":
            cgst_rate, sgst_rate, cess_rate, add_cess_qty = 14, 14, 36, 4170
        else:
            return 0, 0, 0, 0, invoice_total

        # Step 2: Sum of quantity ÷ 100
        qty_div_100 = quantity / 100

        # Step 3: qty_div_100 × add_cess_qty
        add_cess = qty_div_100 * add_cess_qty

        # Step 4: Invoice total - add cess
        taxable_base = invoice_total - add_cess

        # Step 5: (CGST% + SGST% + CESS% + 100)/100 × taxable_base
        factor = (cgst_rate + sgst_rate + cess_rate + 100) / 100
        taxable_value = taxable_base * factor

        # Step 6-8: CGST, SGST, CESS
        cgst = taxable_value * cgst_rate / 100
        sgst = taxable_value * sgst_rate / 100
        cess = taxable_value * cess_rate / 100

        return cgst, sgst, cess, add_cess, invoice_total

    def insert_invoice(self):
        item_name, hsn, quantity, price = self.view.get_invoice_input()
        cgst, sgst, cess, add_cess, total = self.calculate_taxes(hsn, quantity, price)
        self.model.insert_invoice(item_name, hsn, quantity, price, cgst, sgst, cess, add_cess, total)
        self.view.show_message("Invoice inserted successfully!")

    def show_all_invoices(self):
        rows = self.model.fetch_all()
        self.view.show_invoices(rows)

    def update_invoice(self):
        invoice_id = int(input("Enter Invoice ID to update: "))
        item_name, hsn, quantity, price = self.view.get_invoice_input()
        self.model.update_invoice(invoice_id, item_name, hsn, quantity, price)
        self.view.show_message("Invoice updated successfully!")

    def delete_invoice(self):
        invoice_id = int(input("Enter Invoice ID to delete: "))
        self.model.delete_invoice(invoice_id)
        self.view.show_message("Invoice deleted successfully!")

    def search_invoice_by_id(self):
        invoice_id = int(input("Enter Invoice ID: "))
        row = self.model.search_by_id(invoice_id)
        self.view.show_invoices([row] if row else [])

    def search_invoice_by_hsn(self):
        hsn = input("Enter HSN Code: ")
        rows = self.model.search_by_hsn(hsn)
        self.view.show_invoices(rows)

    def clear_all_invoices(self):
        self.model.clear_all()
        self.view.show_message("All invoices cleared successfully!")

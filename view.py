class InvoiceView:
    def show_menu(self):
        print("\n==== SMARTINVO GST BILLING SYSTEM ====")
        print("1. Insert Invoice")
        print("2. Show All Invoices")
        print("3. Update Invoice")
        print("4. Delete Invoice")
        print("5. Search Invoice by ID")
        print("6. Search Invoice by HSN")
        print("7. Clear All Invoices")
        print("8. Exit")
        return input("Enter choice: ")

    def get_invoice_input(self):
        item_name = input("Enter Item Name: ")
        hsn = input("Enter HSN Code (24022030/24022040/24022090): ")
        quantity = int(input("Enter Quantity: "))
        price = float(input("Enter Price per item: "))
        return item_name, hsn, quantity, price

    def show_invoices(self, rows):
        for row in rows:
            print(row)

    def show_message(self, msg):
        print(msg)

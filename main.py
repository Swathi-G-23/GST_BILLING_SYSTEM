from model import InvoiceModel
from view import InvoiceView
from controller import InvoiceController

def main():
    model = InvoiceModel()
    view = InvoiceView()
    controller = InvoiceController(model, view)

    while True:
        choice = view.show_menu()
        if choice == "1":
            controller.insert_invoice()
        elif choice == "2":
            controller.show_all_invoices()
        elif choice == "3":
            controller.update_invoice()
        elif choice == "4":
            controller.delete_invoice()
        elif choice == "5":
            controller.search_invoice_by_id()
        elif choice == "6":
            controller.search_invoice_by_hsn()
        elif choice == "7":
            controller.clear_all_invoices()
        elif choice == "8":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()

import mysql.connector

class InvoiceModel:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Swathi@23",   # 🔹 change this
            database="gst_system"
        )
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS invoices (
            id INT AUTO_INCREMENT PRIMARY KEY,
            item_name VARCHAR(100),
            hsn VARCHAR(20),
            quantity INT,
            price FLOAT,
            cgst FLOAT,
            sgst FLOAT,
            cess FLOAT,
            add_cess FLOAT,
            total FLOAT
        )
        """)
        self.conn.commit()

    def insert_invoice(self, item_name, hsn, quantity, price, cgst, sgst, cess, add_cess, total):
        self.cursor.execute("""
        INSERT INTO invoices (item_name, hsn, quantity, price, cgst, sgst, cess, add_cess, total)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """, (item_name, hsn, quantity, price, cgst, sgst, cess, add_cess, total))
        self.conn.commit()

    def fetch_all(self):
        self.cursor.execute("SELECT * FROM invoices")
        return self.cursor.fetchall()

    def update_invoice(self, invoice_id, item_name, hsn, quantity, price):
        self.cursor.execute("""
        UPDATE invoices SET item_name=%s, hsn=%s, quantity=%s, price=%s WHERE id=%s
        """, (item_name, hsn, quantity, price, invoice_id))
        self.conn.commit()

    def delete_invoice(self, invoice_id):
        self.cursor.execute("DELETE FROM invoices WHERE id=%s", (invoice_id,))
        self.conn.commit()

    def search_by_id(self, invoice_id):
        self.cursor.execute("SELECT * FROM invoices WHERE id=%s", (invoice_id,))
        return self.cursor.fetchone()

    def search_by_hsn(self, hsn):
        self.cursor.execute("SELECT * FROM invoices WHERE hsn=%s", (hsn,))
        return self.cursor.fetchall()

    def clear_all(self):
        self.cursor.execute("TRUNCATE TABLE invoices")
        self.conn.commit()

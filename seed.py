# seed.py
from database import SessionLocal
from models import Employee, Customer, Product, Order
from datetime import datetime

def seed_database():
    db = SessionLocal()
    
    try:
        # Cek apakah sudah ada data
        if db.query(Employee).first():
            print(" Data sudah ada, skip seeding")
            return
        
        print(" Memulai seeding database...")
        
        # ========== SEED EMPLOYEE ==========
        employees = [
            Employee(name="Budi Santoso", position="Manager"),
            Employee(name="Siti Aminah", position="Staff"),
            Employee(name="Ahmad Wijaya", position="Staff"),
            Employee(name="Dewi Kartika", position="Supervisor"),
        ]
        for emp in employees:
            db.add(emp)
        print(f" Added {len(employees)} employees")
        
        # ========== SEED CUSTOMER ==========
        customers = [
            Customer(name="Andi Prasetyo", email="andi@example.com"),
            Customer(name="Rina Susanti", email="rina@example.com"),
            Customer(name="Bambang Sutrisno", email="bambang@example.com"),
            Customer(name="Linda Wati", email="linda@example.com"),
            Customer(name="Eko Prasetyo", email="eko@example.com"),
        ]
        for cust in customers:
            db.add(cust)
        print(f" Added {len(customers)} customers")
        
        # ========== SEED PRODUCT ==========
        products = [
            Product(name="Laptop", price=15000000, stock=10),
            Product(name="Mouse", price=150000, stock=50),
            Product(name="Keyboard", price=350000, stock=30),
            Product(name="Monitor", price=2500000, stock=15),
            Product(name="Printer", price=1800000, stock=8),
        ]
        for prod in products:
            db.add(prod)
        print(f" Added {len(products)} products")
        
        # Commit dulu agar ID tersedia untuk relasi
        db.commit()
        
        # ========== SEED ORDER ==========
        orders = [
            Order(employee_id=1, customer_id=1, product_id=1, quantity=2),
            Order(employee_id=1, customer_id=2, product_id=2, quantity=5),
            Order(employee_id=2, customer_id=3, product_id=3, quantity=1),
            Order(employee_id=2, customer_id=1, product_id=4, quantity=3),
            Order(employee_id=3, customer_id=4, product_id=5, quantity=2),
            Order(employee_id=3, customer_id=5, product_id=1, quantity=1),
            Order(employee_id=4, customer_id=2, product_id=2, quantity=10),
        ]
        for order in orders:
            db.add(order)
        print(f" Added {len(orders)} orders")
        
        db.commit()
        print("Seeding database selesai!")
        
    except Exception as e:
        db.rollback()
        print(f"Error seeding: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
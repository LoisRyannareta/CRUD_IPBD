from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

# 1. Employee (Karyawan)
class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    position = Column(String)

    orders = relationship("Order", back_populates="employee")


# 2. Customer (Pelanggan)
class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String)

    orders = relationship("Order", back_populates="customer")


# 3. Product (Produk)
class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    price = Column(Integer)
    stock = Column(Integer)

    orders = relationship("Order", back_populates="product")


# 4. Order (Transaksi)
class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)

    employee_id = Column(Integer, ForeignKey("employees.id"))
    customer_id = Column(Integer, ForeignKey("customers.id"))
    product_id = Column(Integer, ForeignKey("products.id"))

    quantity = Column(Integer)

    employee = relationship("Employee", back_populates="orders")
    customer = relationship("Customer", back_populates="orders")
    product = relationship("Product", back_populates="orders")
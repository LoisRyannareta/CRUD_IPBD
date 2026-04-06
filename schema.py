from pydantic import BaseModel

# ======================
# EMPLOYEE
# ======================
class EmployeeBase(BaseModel):
    name: str
    position: str

class EmployeeCreate(EmployeeBase):
    pass

class Employee(EmployeeBase):
    id: int

    class Config:
        from_attributes = True


# ======================
# CUSTOMER
# ======================
class CustomerBase(BaseModel):
    name: str
    email: str

class CustomerCreate(CustomerBase):
    pass

class Customer(CustomerBase):
    id: int

    class Config:
        from_attributes = True


# ======================
# PRODUCT
# ======================
class ProductBase(BaseModel):
    name: str
    price: int
    stock: int

class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id: int

    class Config:
        from_attributes = True


# ======================
# ORDER
# ======================
class OrderBase(BaseModel):
    employee_id: int
    customer_id: int
    product_id: int
    quantity: int

class OrderCreate(OrderBase):
    pass

class Order(OrderBase):
    id: int

    class Config:
        from_attributes = True
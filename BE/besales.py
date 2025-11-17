from sqlalchemy import Column, Integer, Unicode, UnicodeText

# بجای ایمپورت declarative_base و بعد ازش یه شی گرفتن، یه فایل جدا واسش گذاشتم و ایمپورتش کردم
from BE.base import Base


class BESales(Base):
    __tablename__ = 'sales'
    id = Column(Integer, primary_key=True)
    sales_product_name = Column(Unicode)
    sales_customer_name = Column(Unicode)
    sales_date = Column(Unicode)
    sales_weight = Column(Integer)
    sales_weight_type = Column(Unicode)
    sales_price = Column(Integer)
    sales_total_price = Column(Integer)
    sales_description = Column(UnicodeText)

    def __init__(self, sales_product_name, sales_customer_name, sales_date, sales_weight, sales_weight_type,
                 sales_price, sales_total_price, sales_description):
        self.sales_product_name = sales_product_name
        self.sales_customer_name = sales_customer_name
        self.sales_date = sales_date
        self.sales_weight = sales_weight
        self.sales_weight_type = sales_weight_type
        self.sales_price = sales_price
        self.sales_total_price = sales_total_price
        self.sales_description = sales_description

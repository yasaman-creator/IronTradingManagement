from sqlalchemy import Column, Integer, Unicode, UnicodeText

# بجای ایمپورت declarative_base و بعد ازش یه شی گرفتن، یه فایل جدا واسش گذاشتم و ایمپورتش کردم
from BE.base import Base


class BEPurchase(Base):
    __tablename__ = 'Purchase'
    id = Column(Integer, primary_key=True)
    purchase_product_name = Column(Unicode)
    purchase_seller_name = Column(Unicode)
    purchase_date = Column(Unicode)
    purchase_weight = Column(Integer)
    purchase_weight_type = Column(Unicode)
    purchase_price = Column(Unicode)
    purchase_total_price = Column(Integer)
    purchase_description = Column(UnicodeText)

    def __init__(self,purchase_product_name, purchase_seller_name, purchase_date, purchase_weight, purchase_weight_type, purchase_price,
                 purchase_total_price, purchase_description):
        self.purchase_product_name = purchase_product_name
        self.purchase_seller_name = purchase_seller_name
        self.purchase_date = purchase_date
        self.purchase_weight = purchase_weight
        self.purchase_weight_type = purchase_weight_type
        self.purchase_price = purchase_price
        self.purchase_total_price = purchase_total_price
        self.purchase_description = purchase_description

# درقسمت BE فقط جدول ها ساخته میشه و داده ها دستکاری نمیشه برای همین sessionmaker نداریم
# اینجا تعریف جدولها(ORM Models) انجام میشه، برای اینکار از SQLAlchemy استفاده کردیم
from sqlalchemy import Column, Integer, Unicode

# ب جای ایمپورت declarative_base و بعد ازش یه شی گرفتن، یه فایل جدا واسش گذاشتم و ایمپورتش کردم
from BE.base import Base


# همه کلاسها از Base ارث بری میکنن و درنهایت با Base.metadata.create_all(engine) همه ساخته میشن
class BEProduct(Base):
    __tablename__ = "product"
    id = Column(Integer, autoincrement=True, primary_key=True)
    product_name = Column(Unicode)
    product_unit = Column(Unicode)  # واحد اندازه گیری، تیرآهن → شاخه،ورق → کیلو، میلگرد → تن
    product_factory = Column(Unicode)
    product_describe = Column(Unicode)  # باید عدد باشه چون دراینده روش محاسبه داری
    product_moadian = Column(Unicode)

    # عملیات نیازی ب ستون نداره و بخشی از برنامه pl هست
    # کلا برای عملیات توی لایه pl هم ایکن سطل زباله و ... نذاشتم
    def __init__(self, product_name, product_unit, product_factory, product_describe, product_moadian):
        self.product_name = product_name
        self.product_unit = product_unit
        self.product_factory = product_factory
        self.product_describe = product_describe
        self.product_moadian = product_moadian

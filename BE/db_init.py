# این فایل وظیفه ی ساخت دیتابیس (جدول ها) رو داره
# این فایل فقط یکبار create_all میزنه و همه ی entityها ساخته میشن
from sqlalchemy import create_engine
from BE.set_connectionstr import SetConnection
# توی این فایل همه ی BEها رو اینپورت کردم تا جداولشون به Base اضافه بشن
# درنتیجه الان همه جداول باهم ساخته میشن چون زیر یک Base مشترک تعریف شدن
from BE.base import Base
from BE.beproduct import BEProduct
from BE.bepeople import BEPerson
from BE.bepurchase import BEPurchase
from BE.besales import BESales


def init_db():
    conn = SetConnection().get_connection_str()
    engine = create_engine(conn)  # ایجاد رشته ی اتصال بین پایتون و sqlserver

    # ساختن تمام جدول‌ها
    Base.metadata.create_all(engine)
    return engine # حتما برگردونیمش تا بعدا بتونیم بهش bind کنیم

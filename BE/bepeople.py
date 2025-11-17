from sqlalchemy import Column, Integer, Unicode, UnicodeText, NVARCHAR

# بجای ایمپورت declarative_base و بعد ازش یه شی گرفتن، یه فایل جدا واسش گذاشتم و ایمپورتش کردم
from BE.base import Base


class BEPerson(Base):
    __tablename__ = 'person'
    id = Column(Integer, primary_key=True)
    person_name = Column(NVARCHAR)  # قبلاً String بود
    person_kind = Column(NVARCHAR)
    person_phone = Column(NVARCHAR)
    person_reagent=Column(NVARCHAR)
    person_national_id=Column(NVARCHAR)
    person_postal_code=Column(NVARCHAR)
    person_address = Column(NVARCHAR)
    person_describe = Column(UnicodeText)  # متن طولانی‌تر

    def __init__(self, person_name,person_kind, person_phone, person_reagent,person_national_id,person_postal_code, person_address, person_describe):
        self.person_name = person_name
        self.person_kind = person_kind
        self.person_phone = person_phone
        self.person_reagent = person_reagent
        self.person_national_id = person_national_id
        self.person_postal_code = person_postal_code
        self.person_address = person_address
        self.person_describe = person_describe

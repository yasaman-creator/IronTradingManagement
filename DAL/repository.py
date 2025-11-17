# عملیات crud که در کلاس Repository قرار میدیم، این sessionها بما میگه که مستقیم با دیتابیس دررابطه ایم
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from BE.set_connectionstr import SetConnection

conn=SetConnection().get_connection_str()
engine = create_engine(conn)
sessions=sessionmaker(bind=engine)
session = sessions()

class Repository:

    def Create(self,obj):
        session.add(obj)
        session.commit()

    def Read_all(self,classname):
        return session.query(classname).all()

    def Read_by_id(self,classname,id):
        return session.query(classname).filter(classname.id == id).first()

    def Update(self,classname,id,**kwargs):
        row=self.Read_by_id(classname,id)
        if row is not None:
            for key, value in kwargs.items():
                setattr(row, key, value)
            session.commit()
            return True
        else:
            return False

    def Delete(self,classname,id):
        row=self.Read_by_id(classname,id)
        if row is not None:
            session.delete(row)
            session.commit()
            return True
        else:
            return False

    def SearchProducts(self,classname,search):
        return session.query(classname).filter(
            (classname.product_name.like(f"%{search}%")) |
            (classname.product_factory.like(f"%{search}%")) |
            (classname.product_describe.like(f"%{search}%")) |
            (classname.product_moadian.like(f"%{search}%"))
        ).all()

    def SearchPeople(self,classname,search):
        return session.query(classname).filter(
            (classname.person_name.like(f"%{search}%")) |
            (classname.person_kind.like(f"%{search}%")) |
            (classname.person_phone.like(f"%{search}%")) |
            (classname.person_reagent.like(f"%{search}%")) |
            (classname.person_national_id.like(f"%{search}%")) |
            (classname.person_postal_code.like(f"%{search}%")) |
            (classname.person_address.like(f"%{search}%")) |
            (classname.person_describe.like(f"%{search}%"))
        ).all()


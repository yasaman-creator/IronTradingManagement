from BE.besales import BESales
from DAL.repository import Repository

class BLLSales:
    def Insert(self, obj):
        repository = Repository()
        repository.Create(obj)

    def SelectAll(self, classname):
        repository = Repository()
        return repository.Read_all(classname)

    def SelectById(self, classname, id):
        repository = Repository()
        return repository.Read_by_id(classname, id)

    def Update(self, classname, id, **kwargs):
        repository = Repository()
        return repository.Update(classname, id, **kwargs)

    def Delete(self, classname, id):
        repository = Repository()
        return repository.Delete(classname, id)

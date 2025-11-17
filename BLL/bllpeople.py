from DAL.repository import Repository


class BLLPeople:
    def Insert(self, obj):
        repository = Repository()
        repository.Create(obj)

    def SelectAll(self, classname):
        repository = Repository()
        x = repository.Read_all(classname)
        return x

    def SelectById(self, classname, id):
        repository = Repository()
        x = repository.Read_by_id(classname, id)
        return x

    def Update(self, classname, id, **kwargs):
        repository = Repository()
        x = repository.Update(classname, id, **kwargs)
        return x

    def Delete(self, classname, id):
        repository = Repository()
        x = repository.Delete(classname, id)
        return x

    def SearchPeople(self,classname,search):
        repository = Repository()
        return repository.SearchPeople(classname, search)

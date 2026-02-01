class Identification:
    iden = {}
    def __init__(self, iden:int, person:dict):
        if str(iden) not in self.iden.keys():
            self.iden[str(iden)] = person
        else:
            raise ValueError(f'Criação do id [{iden}] do personagem "{person['name']}" cancelada, pois já está sendo usado o id.')

    def get_person(self, id):
        return self.iden[str(id)]

class Humano:
    def __init__(self):
        pass

class Lunxs:
    pass


class Person:
    types = {
        'humano': Humano,
        'lunxs': Lunxs
    }
    def __init__(self, id, name:str='Unknown', typ:str='unknown'):
        self.name = name.capitalize()
        self.typ = self.set_typ(typ=typ)
        self.employ = [None, None, None, None]
        self.id = id
        self.person = {'name': self.name, 'type': self.typ, 'employ': self.employ}
        Identification(id, self.person)
        print(f'Personagem {self.name} criado com sucesso.')

    def __dict__(self):
        return self.person

    def __str__(self):
        return f'Esse é o(a) {self.typ}(a) {self.name} de id [{self.id}].'

    def set_typ(self, typ:str='unknown'):
        types = self.types
        if typ.lower().strip() not in types.keys():
            raise NameError(f'O tipo "{typ}" não existe.')
        return typ

if __name__ == '__main__':
    p = Person(0, 'Fellipe', 'Humano')
    p2 = Person(1, 'unknOwn', 'lunxs')
    print(p2)
    print(Identification.iden)
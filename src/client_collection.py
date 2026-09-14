import pandas as pd

class ClientCollection:

    def __init__(self, lista:list):
        self.lista = lista

    def get_client_by_id(self, id):
        print(self.lista)
        lista_ids = []
        for n in self.lista:
            lista_ids.append(n.client_id)
        if id not in lista_ids:
            return "El ID indicado no corresponde a ningún cliente"
        else:
            for n in self.lista:
                if n.client_id == id:
                    return n
                else:
                    pass


    def clients_by_country(self, country):
        lista_paises = []
        for n in self.lista:
            lista_paises.append(n.country)
        if country not in lista_paises:
            return f"No hay ningún cliente registrado en {country}"
        else:
            lista_clientes_pais = []
            for n in self.lista:
                if n.country == country:
                    lista_clientes_pais.append(n.name)
                else:
                    pass
            return lista_clientes_pais
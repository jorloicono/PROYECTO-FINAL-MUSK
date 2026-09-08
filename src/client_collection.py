import pandas as pd

class ClientCollection: # Es importante darle a guardar al archivo de cada clase tras hacer cambios (si no, puede no ejecutar lo que hemos añadido)

    def __init__(self, lista:list):
        self.lista = lista

    def get_client_by_id(self, id): # Devolverá un cliente concreto. Podemos probar a hacerlo para que sólo devuelva el nombre del cliente
        df = pd.DataFrame(self.lista)
        df_index = df.set_index('client_id')
        lista_ids = df.iloc[:, 0].tolist()
        if id not in lista_ids:
            return "El ID indicado no corresponde a ningún cliente"
        else:
            return df_index.loc[id]


    def clients_by_country(self, country): # Devolverá lista de clientes de un país. Podemos probar a hacerlo para que devuelva una lista
        df = pd.DataFrame(self.lista)
        df_index = df.set_index('client_id')
        lista_paises = df.iloc[:, 2].tolist()
        if country not in lista_paises:
            return f"No hay ningún cliente registrado en {country}"
        else:
            consulta_pais = df_index[df_index['country'] == country]
            return consulta_pais
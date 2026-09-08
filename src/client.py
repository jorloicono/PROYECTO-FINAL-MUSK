import pandas as pd
from datetime import datetime

class Client:
    
    def __init__(self, client_id:int, name:str, country:str, signup_date:str | datetime): # Puedo indicar que el atributo signup_date puede ser de 2 tipos
        self.client_id = int(client_id) # Si no lo forzasemos a aparer como int, al ser Pandas, lo guardaría el número como Numpy, y nos escribiría np.int64(client_id)
        self.name = name
        self.country = country
        self.signup_date = signup_date

    def to_dict(self): # Convertirá el objeto (debe ser de Pandas) a un diccionario Python para poder exportarlo como JSON sin dificultad
        return {"client_id": self.client_id,
                "name": self.name,
                "country": self.country,
                "signup_date": self.signup_date}
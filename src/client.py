import pandas as pd
from datetime import datetime

class Client:
    
    def __init__(self, client_id:int, name:str, country:str, signup_date:str | datetime):
        self.client_id = int(client_id)
        self.name = name
        self.country = country
        self.signup_date = signup_date

    def to_dict(self): # Convertirá el objeto a un diccionario Python para poder exportarlo como JSON sin dificultad
        return {"client_id": self.client_id,
                "name": self.name,
                "country": self.country,
                "signup_date": self.signup_date}
class Sale:

    def __init__(self, sale_id:int, client_id, product, category, amount, date):
        self.sale_id = sale_id
        self.client_id = int(client_id) # Si no lo forzasemos a aparer como int, al ser Pandas, lo guardaría el número como Numpy, y nos escribiría np.int64(client_id)
        self.product = product
        self.category = category
        self.amount = int(amount) # Si no lo forzasemos a aparer como int, al ser Pandas, lo guardaría el número como Numpy, y nos escribiría np.int64(amount)
        self.date = date

    def to_dict(self): # Convierte el objeto (debe ser de Pandas) a un diccionario Python para poder exportarlo como JSON sin dificultad
        return {"sale_id": self.sale_id,
                "client_id": self.client_id,
                 "product": self.product,
                 "category": self.category,
                 "amount": self.amount,
                 "date": self.date}
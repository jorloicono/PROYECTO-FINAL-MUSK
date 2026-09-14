import pandas as pd

class SalesCollection:

    def __init__(self, ventas=list):
        self.ventas = ventas

    def sales_by_client(self, client_id): # Todas las ventas de un cliente
#        df = pd.DataFrame(self.lista)
#        df_index = df.set_index('client_id')
#        lista_paises = df.iloc[:, 2].tolist()
        lista_cliente_id = []
        for n in self.ventas:
            lista_cliente_id.append(n.client_id)
        if client_id not in lista_cliente_id:
            return f"No hay ningún cliente registrado con el id {client_id}"
        else:
            lista_ventas_cliente = []
            for n in self.ventas:
                if n.client_id == client_id:
                    lista_ventas_cliente.append(n)
                else:
                    pass
            return lista_ventas_cliente
         
    def total_amount_by_client(self, client_id): # Suma de importes de un cliente
        lista_cliente_id = []
        for n in self.ventas:
            lista_cliente_id.append(n.client_id)
        if client_id not in lista_cliente_id:
            return "El ID indicado no corresponde a ningún cliente"
        else:
            suma_importe_ventas_cliente = 0
            for n in self.ventas:
                if n.client_id == client_id:
                    suma_importe_ventas_cliente += n.amount
                else:
                    pass
        return suma_importe_ventas_cliente

    def total_amount_by_category(self, category): # Suma de ventas de una categoría
        lista_category = []
        for n in self.ventas:
            lista_category.append(n.category)
        if category not in lista_category:
            return "No se ha vendido ningún producto de la categoría indicada"
        else:
            suma_importe_ventas_categoria = 0
            for n in self.ventas:
                if n.category == category:
                    suma_importe_ventas_categoria += n.amount
                else:
                    pass
        return suma_importe_ventas_categoria

    def average_sale_by_client(self, client_id): # Media de gasto por venta para un cliente
        lista_cliente_id = []
        for n in self.ventas:
            lista_cliente_id.append(n.client_id)
        if client_id not in lista_cliente_id:
            return "El ID indicado no corresponde a ningún cliente"
        else:
            suma_numero_ventas_cliente = 0
            suma_importe_ventas_cliente = 0
            for n in self.ventas:
                if n.client_id == client_id:
                    suma_numero_ventas_cliente += 1
                    suma_importe_ventas_cliente += n.amount
                else:
                    pass
            media_venta_cliente = suma_importe_ventas_cliente / suma_numero_ventas_cliente
            return round(float(media_venta_cliente), 2)
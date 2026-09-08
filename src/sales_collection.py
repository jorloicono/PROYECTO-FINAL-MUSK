import pandas as pd

class salestCollection:

    def __init__(self, ventas=list):
        self.ventas = ventas

    def sales_by_client(self, client_id): # Todas las ventas de un cliente
        df = pd.DataFrame(self.ventas)
#        df_index = df.set_index('sale_id')
        lista_clientes = df.iloc[:, 1].tolist()
        if client_id not in lista_clientes:
            return "El ID indicado no corresponde a ningún cliente"
        else:
#            consulta_ventas_cliente = df_index[df_index['client_id'] == client_id]
            consulta_ventas_cliente = df[df['client_id'] == client_id]
#            return f"Ventas correspondientes al cliente con ID {client_id}: \n{consulta_ventas_cliente}"
            return consulta_ventas_cliente # Si incluimos un texto, como en la fila 17, si calculasemos la longintud (len) lo haría mal
         
    def total_amount_by_client(self, client_id): # Suma de importes de un cliente
        df = pd.DataFrame(self.ventas)
        df_index = df.set_index('sale_id')
        lista_clientes = df.iloc[:, 1].tolist()
        if client_id not in lista_clientes:
            return "El ID indicado no corresponde a ningún cliente"
        else:
            consulta_suma_ventas_cliente = df_index[df_index['client_id'] == client_id]
            suma_venta_cliente = consulta_suma_ventas_cliente.groupby('client_id')['amount'].sum()
            return int(suma_venta_cliente.iloc[0]) # Hago lo de iloc[0] porque quiero que me ponga sólo el valor de la suma, y no en formato de DataFrame. Al convertirlo
# en int, además, lo puedo commparar con otros números

    def total_amount_by_category(self, category): # Suma de ventas de una categoría
        df = pd.DataFrame(self.ventas)
        df_index = df.set_index('sale_id')
        lista_categorias = df.iloc[:, 3].tolist()
        if category not in lista_categorias:
            return "No se ha vendido ningún producto de la categoría indicada"
        else:
            consulta_suma_ventas_categoria = df_index[df_index['category'] == category]
#            suma_venta_categoria = consulta_suma_ventas_categoria.groupby('category')['amount'].sum()
            suma_venta_categoria_cliente = consulta_suma_ventas_categoria.groupby('client_id').agg(Total_ventas = ('amount', 'sum')).reset_index()
#            suma_venta_categoria_cliente_maximo = suma_venta_categoria_cliente.groupby('client_id')['Total_ventas'].max()
            return suma_venta_categoria_cliente
#            return suma_venta_categoria.iloc[0] # Esto lo había hecho para que sólo me devolviese el valor de las ventas para la categoría indicada, pero como
# en el ejercicio me pide el cliente con más ventas para la categoría, no haré el código de la línea 37, y sí haré el de la 38, para crear un DataFrame que indique
# la categoría y el cliente.

    def average_sale_by_client(self, client_id): # Media de gasto por venta para un cliente
        df = pd.DataFrame(self.ventas)
        df_index = df.set_index('sale_id')
        lista_clientes = df.iloc[:, 1].tolist()
        if client_id not in lista_clientes:
            return "El ID indicado  no corresponde a ningún cliente"
        else:
            consulta_media_ventas_cliente = df_index[df_index['client_id'] == client_id]
            media_venta_cliente = consulta_media_ventas_cliente.groupby('client_id')['amount'].mean()
            return int(media_venta_cliente.iloc[0])
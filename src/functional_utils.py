def filtro_categoria (categoria, lista_categorias):
    if categoria not in lista_categorias:
                return "No se ha vendido ningún producto de la categoría indicada"
            else:
                consulta_suma_ventas_categoria = df_index[df_index['category'] == category]
    #            suma_venta_categoria = consulta_suma_ventas_categoria.groupby('category')['amount'].sum()
                suma_venta_categoria_cliente = consulta_suma_ventas_categoria.groupby('client_id').agg(Total_ventas = ('amount', 'sum')).reset_index()
    #            suma_venta_categoria_cliente_maximo = suma_venta_categoria_cliente.groupby('client_id')['Total_ventas'].max()
                return suma_venta_categoria_cliente
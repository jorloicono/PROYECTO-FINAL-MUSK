import pandas as pd
import numpy as np

df = pd.read_csv('data/sales.csv', encoding='latin-1', skipinitialspace=True)
df['client_id'] = df['client_id'].astype('Int64') # Hago esto para que, al hacer operaciones aritméticas, no me convierta esa columna en float (es lo que pasa tras operaciones aritméticas)

'''
print(f"10 primeras filas: \n{df.head(10)}") # Estas dos filas son para comprobar que el archivo se va a leer bien
'''
print(f"10 últimas filas: \n{df.tail(10)}") # Estas dos filas son para comprobar que el archivo se va a leer bien


# 1.NÚMERO TOTAL DE CLIENTES -> ESTO SE VA A HACER SOBRE EL JSON (EN PRINCIPIO)

# 2.NÚMERO TOTAL DE VENTAS (TAMAÑO DEL CSV DE VENTAS)
print(f"El número total de actividades de ventas que se ha producido es {len(df)}")

# 3. TOTAL DE INGRESOS POR CLIENTE # Esto también se puede hacer con PANDA
# Para cada cliente:
#      - Filtramos sus ventas (por client_id)
#      - Sumamos amounts

df_modificado = df.set_index('sale_id') # Hago que el índice pase a ser sale_id

df_transpuesto = df_modificado.T # Intercambio entre sí las filas y las columnas

diccionario = df_transpuesto.to_dict() # Convierto el Dataframe en un Diccionario

mi_lista = [] # Voy a crear una lista con todos los clientes, a partir de todos los registros de ventas

for venta in diccionario.keys():
    if diccionario[venta]['client_id'] in mi_lista:
        pass
    else:
        mi_lista.append(diccionario[venta]['client_id'])

for cliente in mi_lista:
    total_ventas_cliente = 0
    for venta in diccionario.keys():
        if diccionario[venta]['client_id'] == cliente:
            total_ventas_cliente += diccionario[venta]['amount']
        else:
            pass
    print(f"Total vengas cliente {cliente}: {total_ventas_cliente}")
        
# 4. NÚMERO DE VENTAS POR CLIENTE
# Simplemente la longitud de sales_by_client(id)

for cliente in mi_lista:
    numero_ventas_cliente = 0
    for venta in diccionario.keys():
        if diccionario[venta]['client_id'] == cliente:
            numero_ventas_cliente += 1
        else:
            pass
    print(f"Número vengas cliente {cliente}: {numero_ventas_cliente}")

# 5. INGRESO PROMEDIO POR VENTA DE CADA CLIENTE # Esto también se puede hacer con PANDA (intentar redondearlo, pero manteniendo decimales)
# Promedio: total_spent / cantidad_ventas

for cliente in mi_lista:
    total_ventas_cliente = 0
    for venta in diccionario.keys():
        if diccionario[venta]['client_id'] == cliente:
            total_ventas_cliente += diccionario[venta]['amount']
        else:
            pass
    numero_ventas_cliente = 0
    for venta in diccionario.keys():
        if diccionario[venta]['client_id'] == cliente:
            numero_ventas_cliente += 1
        else:
            pass
    promedio_venta_cliente = total_ventas_cliente / numero_ventas_cliente
    print(f"El valor medio de las ventas al cliente {cliente} es de {round(promedio_venta_cliente)} €")

# 7. TOTAL DE VENTAS POR CATEGORÍA
# Usando Pandas:
# Agrupar por categoría -> sum amounts
# (df.groupby("category") ["amount"].sum())

ventas_categoria = df.groupby('category')['amount'].sum()
print(f"Importe total de ventas por categoría: \n{ventas_categoria}")

# 8. CLIENTE CON MÁS VENTAS EN UNA CATEGORÍA ESPECÍFICA
# Combina:
#    - filtro por categoría (función pura)
#    - filtrado por cliente
#    - contar ventas
#    - devolver el cliente con máximo

lista_categorias = df['category'].unique() # Saco una lista con los tipos de categoría
# print(f"Lista de las categorías: {lista_categorias}") # Compruebo que me saca lo que necesito
lista_clientes = df['client_id'].unique() # Saco una lista con los clientes
# print(f"Lista de los cliente: {lista_clientes}") # Compruebo que me saca lo que necesito
# filtro_categoria = df[df['category'] == 'Electronics'] # Hago un DataFrame sólo para la categoría Electronics
# print(f"Sólo Electronics: {filtro_categoria}") # Lo imprimo
# filtro_categoria_cliente = filtro_categoria.set_index('client_id') # En el DataFrame de Electronics pongo el cliente como ID
# ventas_cliente_1 = filtro_categoria_cliente.loc[1] # Filtro por el cliente 1
# print(f"Ventas de Electronics a cliente 1: {ventas_cliente_1}") # Lo imprimo
# print(len(ventas_cliente_1)) # Imprimo su longitud
count_sales = np.zeros(len(df)) # Creo una matriz de ceros
df['count_sales'] = count_sales # Concateno esa matriz con el DataFrame original
print(df)
print(len(df)) # Compruebo la longitud del DataFrame
for categoria in lista_categorias: # Haré unas acciones que se repetirán para cada categoría
    filtro_categoria = df[df['category'] == categoria] # Hago un DataFrame sólo para cada categoría. Para ello, la categoría no puede ser el ID
    filtro_categoria_index = filtro_categoria.set_index('category') # Le pongo category como índice, para poder hacer filtros
    print(filtro_categoria_index)
    print(len(filtro_categoria_index))
#    filtro_categoria_index = filtro_categoria.set_index('category') # Le pongo category como índice, para poder hacer filtros
#    for cliente in lista_clientes:
#        filtro_categoria_cliente = filtro_categoria_index[filtro_categoria_index['client_id'] == cliente] # Filtramos para quedarnos sólo con los registros del cliente evaluado
#        print(filtro_categoria_cliente) # Comprobamos lo que aparece para ese cliente. Esto lo hemos hecho para saber cuántas ventas hay para ese cliente de esa categoría
#        filtro_categoria_cliente_index = filtro_categoria.set_index('client_id') # En el DataFrame para la categoría pongo el cliente como ID
#        print(filtro_categoria_cliente_index)
#        ventas_cliente = filtro_categoria_cliente_index.loc[cliente] # Filtro por el cada cliente
#        print(ventas_cliente)
#        print(len(ventas_cliente))
    n = 0
#        print(f"Cliente {cliente} y categoría {categoria}")
    while n < len(filtro_categoria_index) +1:
            print(f"¿Qué cojones coges? {filtro_categoria_index.iloc[n, 1]}")
            filtro_categoria_cliente = filtro_categoria_index[filtro_categoria_index['client_id'] == filtro_categoria_index.iloc[n, 1]]
            print(filtro_categoria_cliente)
            print(len(filtro_categoria_cliente))
            filtro_categoria_index.loc[n, 'count_sales'] = len(filtro_categoria_cliente)
            n += 1
            print(filtro_categoria_index)
            break
    print(filtro_categoria_index)
#    print(f"Dataframe con el conteo: {df}") # He añadido el número de ventas para el cliente 1 en la categoría Electronics. Tengo que hacer lo mismo para lo demás, con un bucle
#    print(f"Dataframe original con índice: {df}") # Lo imprimo
    # maximo_ventas_categoria = df_con_indice.groupby('category')['count_sales'].idxmax()
    maximo_ventas_categoria = filtro_categoria_index.groupby('category')['count_sales'].transform('max')
    # cliente_maximo_ventas_categoria = df_con_indice.loc[maximo_ventas_categoria, ['category', 'client_id', 'count_sales']]
    cliente_maximo_ventas_categoria = filtro_categoria_index[filtro_categoria_index['count_sales'] == maximo_ventas_categoria][['client_id', 'count_sales']]
    cliente_maximo_ventas_categoria_limpio = cliente_maximo_ventas_categoria.drop_duplicates(subset='client_id')
    print(f"Máximo por cliente y categoría {categoria}: {cliente_maximo_ventas_categoria_limpio}")
'''
lista_categorias = df['category'].unique() # Saco una lista con los tipos de categoría
mask = df[df['category'] == 'Electronics']
print(mask)
df_con_indice = mask.set_index('client_id')
print(df_con_indice)
ventas_cliente_1 = df_con_indice.loc[1]
print(ventas_cliente_1)
count_sales = np.zeros(len(mask))
print(count_sales)
mask['count_sales'] = count_sales
print(mask)
n = 0
while n < len(mask) - 1:
    if mask.iloc[n, 1] == 1:
        mask.loc[n, 'count_sales'] = len(ventas_cliente_1)
    n += 1
print(mask) # Con esto he añadido la columna de conteo para cada cliente. Ahora falta sacar el máximo para cada cliente, dentro de cada categoría
cliente_maximo_ventas_categoria = mask.groupby('client_id')['count_sales'].max()
print(cliente_maximo_ventas_categoria)
'''
'''
for categoria in lista_categorias: # Hago un bucle sobre la lista de categorías
    filtro_categoria = df[df['category'] == categoria]
    ventas_categoria = filtro_categoria['client_id'].value_counts() # Cuento el número de ventas por cliente para categoría
    print(ventas_categoria) # Lo siguiente es hacer que me saque el máximo para esas ventas por cliente (¿a qué cliente corresponde?)
    df_ventas_categoria = 
    maximo_ventas_cliente_categoria = ventas_categoria.groupby('client_id').max()
'''

'''
# He intentado hacer esto para ejecutarlo sin Pandas, pero acabo volviendo a Pandas
lista_categorias = []

for venta in diccionario.keys():
    if diccionario[venta]['category'] in lista_categorias:
        pass
    else:
        lista_categorias.append(diccionario[venta]['category'])

for categoria in lista_categorias:
    for cliente in mi_lista:
        numero_ventas_cliente_categoria = 0
        for venta in diccionario.keys():
            if diccionario[venta]['category'] == categoria:
                if diccionario[venta]['client_id'] == cliente:
                    numero_ventas_cliente_categoria += 1
                    file = open(f"Numero_ventas_cliente_{cliente}_{categoria}.csv", "w")
                    file.write(str(categoria))
                    file.write(str(f",{cliente}"))
                    file.write(str(f",{numero_ventas_cliente_categoria}"))
                    file.close()
                else:
                    pass
            else:
                pass
#    file = open(f"Numero_ventas_cliente_{cliente}_{categoria}.csv", "w") -> Si estas líneas las pongo aquí...
#    file.write(str(numero_ventas_cliente_categoria)) ... me irá sobrescribiendo los archivos...
#    file.close() ... y al final sólo quedaría el correspondiente al último cliente.
'''
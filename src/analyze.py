import pandas as pd
import numpy as np
from .client import Client # Si un archivo importa de otro, no se debe hacer también lo inverso, porque daría fallos
from .sale import Sale
from .client_collection import ClientCollection
from .sales_collection import SalesCollection
from datetime import datetime
import json
import os

diccionario_ventas_clientes = {} # Creamos el diccionario que iremos cubriendo y luego pasando a JSON
# Pasamos los archivos de clientes y de ventas a Pandas
df_clients = pd.read_json('data/clients.json')
print(df_clients)

df_sales = pd.read_csv('data/sales.csv', encoding='latin-1', skipinitialspace=True)
# df_sales['client_id'] = df_sales['client_id'].astype('Int64') # Hago esto para que, al hacer operaciones aritméticas, no me convierta esa columna en float
                                                  # (es lo que pasaría tras hacer operaciones aritméticas). No lo tengo en cuenta de momento, porque, al generar una lista,
                                                  # me incluye eso de int64 en el dato
print(df_sales)

df_clients_indice = df_clients.set_index('client_id') # Pongo el id de cliente como índice, para luego poder buscar con loc
df_sales_indice = df_sales.set_index('sale_id') # Pongo el id de la venta como índice, también para buscar con loc

# Compruebo que los métodos de las clases Client y Sale funcionan. Esto es lo que me propuso la AI de WhatsApp
# Sin embargo, yo lo he incluido en la creación de la lista que necesito para la clase ClientCollection
# Con lo que propuso la AI se crea una lista de OBJETOS, pero yo he creado una lista de diccionarios, para crear un dataframe a partir de ella
'''
prueba_client = Client(df_clients.iloc[1, 0], df_clients.iloc[1, 1], df_clients.iloc[1, 2], df_clients.iloc[1, 3])
print(prueba_client.to_dict())

n = 0
while n < len(df_sales):
    prueba_sale = Sale(df_sales.iloc[n, 0], df_sales.iloc[n, 1], df_sales.iloc[n, 2], df_sales.iloc[n, 3], df_sales.iloc[n, 4], df_sales.iloc[n, 5])
    print(prueba_sale.to_dict())
    n += 1
'''

# Creamos una lista de Client, necesaria para la clase ClientCollection (de paso, comprobamos que el método de la clase Client funciona)
lista_clientes = [] # Tomando como referencia la clase Client, vamos a crear una lista de objetos que tengan su estructura
n = 0
while n < len(df_clients): # Esto recorre el Dataframe como si fuese una lista
    relacion_clientes = Client(df_clients.iloc[n, 0], df_clients.iloc[n, 1], df_clients.iloc[n, 2], df_clients.iloc[n, 3])
    lista_clientes.append(relacion_clientes.to_dict())
    n += 1
#    lista_clientes.append(Client(row['client_id'], row['name'], row ['country'], row ['signup_date'])) Esto era parte de lo que decía AI de WhatsApp

print("Lista clientes:")
print(lista_clientes)

# Comprobamos que los métodos de la clase ClientCollection funcionan (al dejarlo para presentar, incluiremos input)

print("Clase ClientCollection:")
print("Método get_by_id")
base_datos_clientes = ClientCollection(lista_clientes)
print(base_datos_clientes.get_client_by_id(1))
print("Método clients_by_country")
print(base_datos_clientes.clients_by_country("Italy"))

# 1. NÚMERO TOTAL DE CLIENTES
# Cuenta cuántos clientes hay en el JSON

print("EJERCICIO UNO")
numero_total_clientes = len(df_clients)
print(f"Número de clientes en la base de datos: \n{len(df_clients)}")
print("-----")

sumario = {}
sumario["total_clients"] = numero_total_clientes

# 2.NÚMERO TOTAL DE VENTAS
# Tamaño del CSV de ventas

print("EJERCICIO DOS")
numero_total_ventas = len(df_sales)
print(f"Número total de ventas contabilizadas: \n{numero_total_ventas}")
print("-----")

sumario["total_sales"] = numero_total_ventas

importe_ventas = df_sales.iloc[:, 4].tolist()
suma_ventas = 0
for venta in importe_ventas:
    suma_ventas += venta
sumario["total_revenue"] = int(suma_ventas)
diccionario_ventas_clientes["summary"] = sumario
print(diccionario_ventas_clientes)
print("-----")

# 3. TOTAL DE INGRESOS POR CLIENTE
# Para cada cliente:
#      - Filtramos sus ventas (por client_id)
#      - Sumamos amounts

print("EJERCICIO TRES")

# Creamos una lista de Sale, necesaria apra la clase salestCollection (de paso, comprobamos que el método de la clase Sale funciona)
lista_ventas = [] # Tomando como referencia la clase Sale, vamos a crear una lista de objetos que tengan su estructura
n = 0
while n < len(df_sales): # Esto recorre el DataFrame como si fuese una lista
    relacion_ventas = Sale(df_sales.iloc[n, 0], df_sales.iloc[n, 1], df_sales.iloc[n, 2], df_sales.iloc[n, 3], df_sales.iloc[n, 4], df_sales.iloc[n, 5])
    lista_ventas.append(relacion_ventas.to_dict())
    n +=1

# print("Lista ventas:")
# print(lista_ventas)

# Creamos una lista de Sale, para probar la clase salestCollection. Esto es lo que me propuso la AI de WhatsApp
# Sin embargo, yo lo he incluido en la creación de la lista que necesito para la clase ClientCollection
# Con lo que propuso la AI se crea una lista de OBJETOS, pero yo he creado una lista de diccionarios, para crear un dataframe a partir de ella
'''
lista_ventas = [] # Tomando como referencia la clase Sale, vamos a crear una lista de objetos que tengan su estructura
for _, row in df_sales.iterrows(): # Esto recorre el Dataframe como si fuese una lista
    lista_ventas.append(Sale(row['sale_id'], row['client_id'], row['product'], row['category'], row['amount'], row['date']))
'''
base_datos_ventas = salestCollection(lista_ventas)

# print(base_datos_ventas.sales_by_client(1))
print(f"Total de ingresos por cliente: \n{base_datos_ventas.total_amount_by_client(1)}")
print("-----")

# 4. NÚMERO DE VENTAS POR CLIENTE
# Simplemente la longitud de sales_by_client(id)

print("EJERCICIO CUATRO")
print(base_datos_ventas.sales_by_client(1))
print(f"Número de ventas por cliente: \n{len(base_datos_ventas.sales_by_client(1))}")
print("-----")

# 5. INGRESO PROMEDIO POR VENTA DE CADA CLIENTE
# promedio = total_spent / cantidad_ventas

print("EJERCICIO CINCO")
print(f"Ingreso promedio por venta de cada cliente: \n{base_datos_ventas.average_sale_by_client(1)}")
print("-----")

clientes_lista = []

lista_clientes_ids = df_clients.iloc[:, 0].tolist()
cliente = 1

while cliente <= len(lista_clientes_ids):
    cliente_id_diccionario = {"client_id": cliente,
                              "name": df_clients.iloc[cliente - 1, 1],
                              "total_spent": base_datos_ventas.total_amount_by_client(cliente),
                              "sale_count": len(base_datos_ventas.sales_by_client(cliente)),
                              "average_sale": base_datos_ventas.average_sale_by_client(cliente)}
    clientes_lista.append(cliente_id_diccionario)
    cliente += 1

diccionario_ventas_clientes["clients"] = clientes_lista

# 6. CLIENTE CON MAYOR GASTO POR PAÍS
# Cruce de datos:
# Agrupar cliente por country
# Calcular gastor por cliente (colección de ventas)
# Elegir el de mayor total

print("EJERCICIO SEIS")
df_clientes_ventas = pd.merge(df_clients_indice, df_sales_indice, on='client_id', how='inner') # Juntamos los 2 dataframes en uno
df_clientes_ventas_suma = df_clientes_ventas.groupby(['client_id', 'name', 'country']).agg(total_ventas=('amount', 'sum')).reset_index() # Agrupamos por país (y por cliente.
# Hay un cliente por cada país), obteniendo la suma de las ventas de cada uno
suma_ventas_pais = df_clientes_ventas_suma.groupby(['client_id', 'name', 'country']).agg(maximo_ventas=('total_ventas', 'max')).reset_index() # Sacamos el máximo para cada país (al haber un cliente por cada país,
# el resultado es parecido al anterior, pero el último sale en una serie, no en un DataFrame)
print(f"Cliente con mayor gasto por país: \n{suma_ventas_pais}")
print("-----")
# suma_ventas_pais_maximo_error = suma_ventas_pais.groupby(['client_id', 'country']).agg(total_ventas=('amount', 'max')).reset_index() # No podemos hacer esto en este caso
# porque lo estaríamos haciendo sobre una serie, y sólo puede hacerse sobre un DataFrame
# suma_ventas_pais_maximo = suma_ventas_pais.max() # Esto mostraría el máximo global (comparando todos los países)
# print(suma_ventas_pais_maximo)

top_pais = {}
lista_paises = df_clients.iloc[:, 2].tolist()
df_clients_index_country = suma_ventas_pais.set_index('country')
for pais in lista_paises:
    top_pais[pais] = df_clients_index_country.loc[pais, 'name']

diccionario_ventas_clientes['top_client_by_country'] = top_pais

# 7. TOTAL DE VENTAS POR CATEGORÍA
# Usando pandas:
# Agrupar por categoría -> sum amounts

print("EJERCICIO SIETE")
df_sales_category = df_sales_indice.groupby('category').agg(suma_ventas_categoria=('amount', 'sum')).reset_index()
print(f"Total de ventas por catedgoría: \n{df_sales_category}")
print("-----")

ventas_categoria = {}
lista_categorias = df_sales.iloc[:, 3].tolist()
df_sales_index_category = df_sales_category.set_index('category')
for categoria in lista_categorias:
    ventas_categoria[categoria] = int(df_sales_index_category.loc[categoria, 'suma_ventas_categoria'])

diccionario_ventas_clientes['sales_by_category'] = ventas_categoria

# 8. CLIENTES CON MÁS VENTAS EN UNA CATEGORÍA ESPECÍFICA

print("EJERCICIO OCHO")
print(base_datos_ventas.total_amount_by_category("Electronics"))
ventas_cliente_categoria = base_datos_ventas.total_amount_by_category("Electronics")
ventas_cliente_categoria_maximo = ventas_cliente_categoria.loc[ventas_cliente_categoria['Total_ventas'].idxmax()] # Hacemos esto para sacar el máximo. Si quisiésemos
# todas las líneas (nos pone el valor de cada columna, dentro de la fila del máximo) en caso de empate, la estructura sería df[df['nombre_columna'] == df
# ['nombre_columna'].max()], teniendo en cuenta que "nombre_columna" será en la que se fije para buscar el máximo. Aunque usemos loc, no es necesario que antes
# hayamos definido el índice.
print(ventas_cliente_categoria_maximo)
print("-----")

# 9. NÚMERO DE CLIENTES QUE SUPERAN UN GASTO MÍNIMO
# Ejemplo: gasto mínimo = 500 €
# Requiere:
#       Bucles
#       Condicionales
#       Cruce de cliente + ventas (total_amount_by_client(id))

print("EJERCICIO NUEVE")

lista_clientes = df_clients.iloc[:, 0].tolist()
lista_clientes_500 = 0

for cliente in lista_clientes:
    lista_clientes_id = base_datos_ventas.total_amount_by_client(cliente)
    if lista_clientes_id >= 500:
        lista_clientes_500 += 1

print(f"Número de clientes con gasto mayor o igual a 500 euros: {lista_clientes_500}")

clientes_gasto_minimo = []
for cliente in lista_clientes:
    lista_clientes_id = base_datos_ventas.total_amount_by_client(cliente)
    if lista_clientes_id >= 500:
        clientes_gasto_minimo.append(df_clients_indice.loc[cliente, 'name'])


diccionario_ventas_clientes['high_speding_clients'] = clientes_gasto_minimo

# 10. VENTAS ACUMULADAS MES A MES
# Con Pandas
#       Convertir la fecha a datetime
#       Extraer año-mes (df["date"].dt.to_period("M"))
#       Agrupar (groupby) y sumar

print("EJERCICIO DIEZ")

df_sales['date'] = df_sales['date'].map(lambda x: datetime.strptime(x, "%Y-%m-%d")) # Convierto, cada valor de la columna "date", a datetime
df_sales['date'] = df_sales['date'].map(lambda x: x.to_period("M")) # Transformo cada valor de la columna "date", para pasarlo a formato de mes
# df_sales['date'] = df_sales['date'].map(lambda x: x.month) # Esto también modifica la fecha, pero, mientras la línea anterior incluye mes y año, esta sólo devuelve el mes.
# A falta de comprobarlo, esto no podría diferenciar, en principio, Enero de 2025 de Enero de 2026, por ejemplo (para sólo año sería x.year)
# df_sales_cambio_fecha = df_sales['date'].dt.to_period("M") # Esto me devuelve una serie con los valores de las fechas, pero yo quiero un dataframe, como en la fila 187
print(df_sales)
total_ventas_mes = df_sales.groupby('date').agg(total_ventas_mes=('amount', 'sum')).reset_index()
print(f"Total de ventas por mes: \n{total_ventas_mes}")

ventas_mes = {}
lista_meses = df_sales.iloc[:, 5].tolist()
for mes in lista_meses:
    ventas_mes[str(total_ventas_mes.iloc[0, 0])] = int(total_ventas_mes.iloc[0, 1])

diccionario_ventas_clientes['monthly_sales'] = ventas_mes
print(diccionario_ventas_clientes)
print("--------")

generate_report = json.dumps(diccionario_ventas_clientes, indent=4)
print(f"INFORME JSON:\n{generate_report}")
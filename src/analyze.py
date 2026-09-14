import pandas as pd
import numpy as np
from .client import Client # Si un archivo importa de otro, no se debe hacer también lo inverso, porque daría fallos
from .sale import Sale
from .client_collection import ClientCollection
from .sales_collection import SalesCollection
from .functional_utils import total_sales_by_category
from datetime import datetime
import json
import os

df_clients = pd.read_json('data/clients.json')

df_sales = pd.read_csv('data/sales.csv', encoding='latin-1', skipinitialspace=True)

df_clients_indice = df_clients.set_index('client_id') # Pongo el id de cliente como índice, para luego poder buscar con loc
df_sales_indice = df_sales.set_index('sale_id') # Pongo el id de la venta como índice, también para buscar con loc

# Creamos una lista de Client, necesaria para la clase ClientCollection (de paso, comprobamos que el método de la clase Client funciona)
lista_clientes = [] # Tomando como referencia la clase Client, vamos a crear una lista de objetos que tengan su estructura
for _, row in df_clients.iterrows():
    lista_clientes.append(Client(row['client_id'], row['name'], row ['country'], row ['signup_date']))

# Comprobamos que los métodos de la clase ClientCollection funcionan


print("Clase ClientCollection:")
print("Método get_by_id")
base_datos_clientes = ClientCollection(lista_clientes)
print(base_datos_clientes.get_client_by_id(1).name)
print("Método clients_by_country")
print(base_datos_clientes.clients_by_country("France"))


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

# Lo siguiente no aparece en ninguno de los 10 ejercicios detallados, pero sí se incluye en el informe
importe_ventas = df_sales.iloc[:, 4].tolist()
suma_ventas = 0
for venta in importe_ventas:
    suma_ventas += venta
sumario["total_revenue"] = int(suma_ventas)
print("-----")

# 3. TOTAL DE INGRESOS POR CLIENTE
# Para cada cliente:
#      - Filtramos sus ventas (por client_id)
#      - Sumamos amounts

print("EJERCICIO TRES")

lista_ventas = [] # Tomando como referencia la clase Sale, vamos a crear una lista de objetos que tengan su estructura
for _, row in df_sales.iterrows(): # Esto recorre el Dataframe como si fuese una lista
    lista_ventas.append(Sale(row['sale_id'], row['client_id'], row['product'], row['category'], row['amount'], row['date']))

base_datos_ventas = SalesCollection(lista_ventas)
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

top_pais = {}
lista_paises = df_clients.iloc[:, 2].tolist()
df_clients_index_country = suma_ventas_pais.set_index('country')
for pais in lista_paises:
    top_pais[pais] = df_clients_index_country.loc[pais, 'name']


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
    ventas_categoria[categoria] = float(df_sales_index_category.loc[categoria, 'suma_ventas_categoria'])


# 8. CLIENTES CON MÁS VENTAS EN UNA CATEGORÍA ESPECÍFICA

print("EJERCICIO OCHO")
print(total_sales_by_category(df_clientes_ventas, "Electronics"))
ventas_cliente_categoria = total_sales_by_category(df_clientes_ventas, "Electronics")
ventas_cliente_categoria_maximo = ventas_cliente_categoria.loc[ventas_cliente_categoria['amount'].idxmax()]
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


# 10. VENTAS ACUMULADAS MES A MES
# Con Pandas
#       Convertir la fecha a datetime
#       Extraer año-mes (df["date"].dt.to_period("M"))
#       Agrupar (groupby) y sumar

print("EJERCICIO DIEZ")

df_sales['date'] = df_sales['date'].map(lambda x: datetime.strptime(x, "%Y-%m-%d")) # Convierto, cada valor de la columna "date", a datetime
df_sales['date'] = df_sales['date'].map(lambda x: x.to_period("M")) # Transformo cada valor de la columna "date", para pasarlo a formato de mes
total_ventas_mes = df_sales.groupby('date').agg(total_ventas_mes=('amount', 'sum')).reset_index()
print(f"Total de ventas por mes: \n{total_ventas_mes}")

ventas_mes = {}
lista_meses = df_sales.iloc[:, 5].tolist()
for mes in lista_meses:
    ventas_mes[str(total_ventas_mes.iloc[0, 0])] = int(total_ventas_mes.iloc[0, 1])

print("--------")

def generate_report():
    informe = {}
    informe["summary"] = sumario # EJERCICIO 2
    informe["clients"] = clientes_lista # EJERCICIO 5
    informe['top_client_by_country'] = top_pais # EJERCICIO 6
    informe['sales_by_category'] = ventas_categoria # EJERCICIO 7
    informe['high_spending_clients'] = clientes_gasto_minimo # EJERCICIO 9
    informe['monthly_sales'] = ventas_mes # EJERCICIO 10
    return informe

print(generate_report)
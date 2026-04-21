import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Configuración visual
sns.set(style="whitegrid")

# Cargar datos
df = pd.read_csv('D:/Users/Alejandro/Documents/Analisis de datos/Proyecto 1/data/samplesuperstore.csv', encoding='latin1')

# Vista general
print(df.head())
print(df.info())

# Convertir fechas
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Crear columna de mes-año
df['YearMonth'] = df['Order Date'].dt.to_period('M')

#Top productos
top_products = (
    df.groupby('Product Name')['Sales']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_products)

# Gráfica
top_products.plot(kind='barh')
plt.title('Top 10 Productos por Ventas')
plt.xlabel('Ventas')
plt.gca().invert_yaxis()
plt.show()

#Venta vs Ganancia

plt.figure(figsize=(8,6))
sns.scatterplot(data=df, x='Sales', y='Profit')

plt.title('Ventas vs Ganancia')
plt.xlabel('Ventas')
plt.ylabel('Ganancia')

plt.show()

#Venta por mes

sales_by_month = df.groupby('YearMonth')['Sales'].sum()

print(sales_by_month)

sales_by_month.plot()
plt.title('Ventas por Mes')
plt.xlabel('Mes')
plt.ylabel('Ventas')
plt.xticks(rotation=45)

plt.show()

#Ventas por categoría
sales_by_category = df.groupby('Category')['Sales'].sum()

print(sales_by_category)

sales_by_category.plot(kind='bar')
plt.title('Ventas por Categoría')
plt.xlabel('Categoría')
plt.ylabel('Ventas')

plt.show()

#Ganancia por categoría
profit_by_category = df.groupby('Category')['Profit'].sum()

profit_by_category.plot(kind='bar')
plt.title('Ganancia por Categoría')
plt.xlabel('Categoría')
plt.ylabel('Ganancia')

plt.show()

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.functions import col, desc, avg
from pyspark.sql.types import *

# Crear sesión Spark
spark = SparkSession.builder \
    .appName("ExamenBigData") \
    .getOrCreate()

# Leer JSON
df = spark.read.json("data/ventas_dataset.json")

print("=== SCHEMA ORIGINAL ===")
df.printSchema()

print("=== PRIMEROS REGISTROS ===")
df.show(5)

# Limpieza
df = df.dropDuplicates()
df = df.filter(col("precio") != "ERROR")
df = df.withColumn("precio", col("precio").cast("double"))

# Columna ingresos
df = df.withColumn("ingresos", col("precio") * col("cantidad"))

print("=== TOTAL REGISTROS LIMPIOS ===")
print(df.count())

# Forzar ejecución
df.cache()
df.count()

# =========================
# ANÁLISIS (FASE 2)
# =========================

# TOP 10 PRODUCTOS
print("=== TOP 10 PRODUCTOS ===")
top_productos = df.groupBy("producto") \
    .agg(sum("cantidad").alias("total_vendidos")) \
    .orderBy(desc("total_vendidos"))

top_productos.show(10)

# INGRESOS POR REGIÓN
print("=== INGRESOS POR REGION ===")
ingresos_region = df.groupBy("region") \
    .agg(sum("ingresos").alias("total_ingresos")) \
    .orderBy(desc("total_ingresos"))

ingresos_region.show()

# MÉTODOS DE PAGO
print("=== METODOS DE PAGO ===")
metodos_pago = df.groupBy("metodo_pago") \
    .count() \
    .orderBy(desc("count"))

metodos_pago.show()

# SATISFACCIÓN
print("=== SATISFACCION POR REGION ===")
satisfaccion = df.groupBy("region") \
    .agg(avg("satisfaccion").alias("promedio_satisfaccion"))

satisfaccion.show()

# INCIDENCIAS
print("=== INCIDENCIAS ===")
incidencias = df.filter(col("incidencia") != "Ninguna") \
    .groupBy("sucursal") \
    .count() \
    .orderBy(desc("count"))

incidencias.show()

# VENTAS POR DÍA
print("=== VENTAS POR DIA ===")
ventas_dia = df.groupBy("fecha") \
    .agg(sum("ingresos").alias("ventas_totales")) \
    .orderBy(desc("ventas_totales"))

ventas_dia.show()

# Guardar JSON limpio (opcional)
df.write.mode("overwrite").json("data/dataset_limpio")

# =========================
# EXPORTAR PARA GRAFANA (SQLite)
# =========================
import sqlite3

# Crear conexión a la base de datos
conn = sqlite3.connect('dashboard_examen.db')

# Guardar cada tabla
top_productos.toPandas().to_sql('top_productos', conn, if_exists='replace', index=False)
ingresos_region.toPandas().to_sql('ingresos_region', conn, if_exists='replace', index=False)
metodos_pago.toPandas().to_sql('metodos_pago', conn, if_exists='replace', index=False)
satisfaccion.toPandas().to_sql('satisfaccion_region', conn, if_exists='replace', index=False)
incidencias.toPandas().to_sql('incidencias_sucursal', conn, if_exists='replace', index=False)
ventas_dia.toPandas().to_sql('ventas_dia', conn, if_exists='replace', index=False)

# Cerrar conexión
conn.close()

print("=" * 50)
print("✅ Proceso completado correctamente.")
print("✅ Base de datos 'dashboard_examen.db' creada.")
print("✅ Lista para importar en Grafana")
print("=" * 50)

spark.stop()
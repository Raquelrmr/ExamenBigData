import json
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker('es_MX')

regiones = ["Norte", "Sur", "Centro", "Occidente"]
sucursales = ["CDMX", "Toluca", "Monterrey", "Guadalajara", "Puebla"]
productos = [
    ("Laptop", "Tecnología"),
    ("Mouse", "Tecnología"),
    ("Teclado", "Tecnología"),
    ("Silla", "Muebles"),
    ("Escritorio", "Muebles"),
    ("Monitor", "Tecnología"),
    ("Celular", "Electrónica"),
    ("Tablet", "Electrónica")
]

metodos_pago = [
    "Tarjeta",
    "Efectivo",
    "Transferencia",
    "PayPal"
]

incidencias = [
    "Ninguna",
    "Retraso",
    "Producto dañado",
    "Error de envío",
    None
]

dataset = []

for i in range(1000):

    producto, categoria = random.choice(productos)

    precio = round(random.uniform(100, 30000), 2)
    cantidad = random.randint(1, 10)

    registro = {
        "id_venta": i + 1,
        "fecha": (
            datetime.now() - timedelta(days=random.randint(0, 365))
        ).strftime("%Y-%m-%d"),

        "sucursal": random.choice(sucursales),
        "region": random.choice(regiones),

        "producto": producto,
        "categoria": categoria,

        "precio": precio,
        "cantidad": cantidad,

        "metodo_pago": random.choice(metodos_pago),

        "satisfaccion": random.randint(1, 5),

        "tiempo_entrega": round(random.uniform(1, 15), 2),

        "descuento": round(random.uniform(0, 0.30), 2),

        "inventario_restante": random.randint(0, 500),

        "incidencia": random.choice(incidencias)
    }

    # Simular valores nulos
    if random.random() < 0.05:
        registro["satisfaccion"] = None

    # Simular errores de captura
    if random.random() < 0.03:
        registro["precio"] = "ERROR"

    dataset.append(registro)

# Simular duplicados
dataset.extend(dataset[:20])

with open("data/ventas_dataset.json", "w", encoding="utf-8") as archivo:
    for registro in dataset:
        archivo.write(json.dumps(registro, ensure_ascii=False) + "\n")
        
print("Dataset generado correctamente.")
print(f"Total de registros: {len(dataset)}")
import pandas as pd
import random
import faker

# Inicializar generador de datos
fake = faker.Faker("es_CO")

# Listas de referencia
ciudades = ["Medellín", "Bogotá", "Cali", "Barranquilla", "Cartagena", "Bucaramanga", "Pereira", "Manizales"]
transportes = ["Terrestre", "Aéreo", "Marítimo"]
productos = ["Alimentos", "Textiles", "Tecnología", "Repuestos", "Farmacéuticos"]
estados = ["Entregado", "En tránsito", "Retrasado"]

# Generar 5000 registros
data = []
for i in range(1, 5001):
    envio = {
        "ID_Envio": i,
        "Fecha_Envio": fake.date_between(start_date="-2y", end_date="today"),
        "Cliente": fake.company(),
        "Ciudad_Origen": random.choice(ciudades),
        "Ciudad_Destino": random.choice(ciudades),
        "Tipo_Transporte": random.choice(transportes),
        "Producto": random.choice(productos),
        "Cantidad": random.randint(1, 500),
        "Peso_kg": round(random.uniform(5, 2000), 2),
        "Costo": round(random.uniform(50000, 5000000), 0),
        "Estado_Envio": random.choice(estados),
        "Responsable": fake.name()
    }
    data.append(envio)

# Crear DataFrame y exportar a Excel
df = pd.DataFrame(data)
df.to_excel(r"C:\Users\usuario\Downloads\logistica_5000.xlsx", index=False)
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)
random.seed(42)

# --- Configuración ---
categorias = ["Materiales de construcción", "Herramientas", "Insumos eléctricos", "Plomería", "Pintura y revestimientos"]
proveedores = {
    "Materiales de construcción": ["Distribuidora Norte S.A.", "ConstruMar SRL", "AgroMat S.A."],
    "Herramientas":               ["HerraMax S.A.", "ToolPro SRL", "FerroSur S.A."],
    "Insumos eléctricos":         ["ElectroPlus SRL", "Luminex S.A.", "CableNet SRL"],
    "Plomería":                   ["AguaFlow S.A.", "TuboFlex SRL", "PlomaArgentina S.A."],
    "Pintura y revestimientos":   ["ColorMax S.A.", "PinturaTotal SRL", "RevestiAr S.A."],
}
regiones = ["AMBA", "Córdoba", "Rosario", "Mendoza", "Tucumán"]

# --- Generar 1000 registros de ventas ---
registros = []
fecha_inicio = datetime(2023, 1, 1)

for i in range(1000):
    categoria = random.choice(categorias)
    proveedor = random.choice(proveedores[categoria])
    region = random.choice(regiones)

    # Estacionalidad: más ventas en verano (ene-mar) y primavera (sep-nov)
    dias_offset = random.randint(0, 364)
    fecha = fecha_inicio + timedelta(days=dias_offset)
    mes = fecha.month
    factor_estacional = 1.3 if mes in [1, 2, 3, 9, 10, 11] else 0.85

    # Costos y precios con inflación mensual ~6%
    costo_base = np.random.uniform(5000, 80000)
    inflacion = (1.06 ** (mes - 1))
    costo = round(costo_base * inflacion * factor_estacional, 2)
    margen = np.random.uniform(0.12, 0.45)
    precio_venta = round(costo * (1 + margen), 2)
    ganancia = round(precio_venta - costo, 2)

    # Algunos proveedores con demoras (realismo)
    dias_entrega = np.random.randint(1, 25)
    entrega_a_tiempo = "Sí" if dias_entrega <= 10 else "No"

    registros.append({
        "id_venta": i + 1001,
        "fecha": fecha.strftime("%Y-%m-%d"),
        "mes": mes,
        "categoria": categoria,
        "proveedor": proveedor,
        "region": region,
        "costo": costo,
        "precio_venta": precio_venta,
        "ganancia": ganancia,
        "margen_pct": round(margen * 100, 1),
        "dias_entrega": dias_entrega,
        "entrega_a_tiempo": entrega_a_tiempo,
    })

df = pd.DataFrame(registros)
df = df.sort_values("fecha").reset_index(drop=True)
df.to_csv("/home/claude/proyecto_github/data/ventas_costos_2023.csv", index=False)
print(f"Dataset generado: {len(df)} registros")
print(df.head())
print(df.dtypes)

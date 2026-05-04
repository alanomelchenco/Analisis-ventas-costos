# Análisis de Ventas y Costos — Empresa de Distribución (2023)

Análisis exploratorio de datos (EDA) sobre el registro de ventas y costos de una empresa distribuidora durante el año 2023. El objetivo es identificar patrones de rentabilidad, variaciones de costos y desempeño de proveedores para apoyar la toma de decisiones operativas.

Dataset generado con datos simulados que replican condiciones reales del sector: inflación mensual, estacionalidad por trimestre y variabilidad de márgenes por categoría.

---

## Objetivos

1. Entender la estructura y calidad del dataset
2. Limpiar y preparar los datos para el análisis
3. Analizar la evolución mensual de ventas, costos y ganancia
4. Comparar el desempeño por categoría de producto — volumen y rentabilidad
5. Evaluar el desempeño de proveedores cruzando volumen con cumplimiento de entregas
6. Comparar la distribución de ventas por región y trimestre
7. Analizar la distribución de márgenes para detectar oportunidades de mejora

---

## Estructura del proyecto

```
analisis-ventas-costos/
├── data/
│   └── ventas_costos_2023.csv       # Dataset principal (1.000 registros)
├── notebooks/
│   └── analisis_ventas_costos.ipynb # Notebook con el análisis completo
├── img/
│   ├── 01_evolucion_mensual.png
│   ├── 02_analisis_categoria.png
│   ├── 03_desempeno_proveedores.png
│   ├── 04_ventas_region_trimestre.png
│   └── 05_distribucion_margenes.png
├── generar_dataset.py               # Script para reproducir el dataset
└── README.md
```

---

## Dataset

| Campo | Descripción |
|---|---|
| `id_venta` | Identificador único de la venta |
| `fecha` | Fecha de la transacción (2023) |
| `categoria` | Categoría del producto |
| `proveedor` | Proveedor asociado |
| `region` | Región de venta |
| `costo` | Costo de adquisición ($) |
| `precio_venta` | Precio de venta al cliente ($) |
| `ganancia` | Ganancia bruta ($) |
| `margen_pct` | Margen de ganancia (%) |
| `dias_entrega` | Días hasta la entrega |
| `entrega_a_tiempo` | Si la entrega fue puntual (Sí/No) |

---

## Resultados principales

**KPIs 2023**

| Indicador | Valor |
|---|---|
| Ventas totales | $83.1M |
| Costos totales | $64.6M |
| Ganancia total | $18.5M |
| Margen promedio | 28.4% |
| Entregas a tiempo | 40.6% |

**Hallazgos clave**

- Plomería fue la categoría con mayor volumen de ventas durante el año
- Materiales de construcción registró el margen promedio más alto
- El bajo porcentaje de entregas a tiempo (40.6%) representa una oportunidad de mejora en la gestión de proveedores
- Tucumán lideró la facturación por región
- Se observa estacionalidad en Q1 y Q3, con mayor actividad en esos trimestres

---

## Visualizaciones

### Evolución mensual
![Evolución mensual](img/01_evolucion_mensual.png)

### Análisis por categoría
![Categorías](img/02_analisis_categoria.png)

### Desempeño de proveedores
![Proveedores](img/03_desempeno_proveedores.png)

### Ventas por región y trimestre
![Regiones](img/04_ventas_region_trimestre.png)

### Distribución de márgenes
![Márgenes](img/05_distribucion_margenes.png)

---

## Cómo ejecutar

```bash
git clone https://github.com/alanomelchenco/analisis-ventas-costos.git
cd analisis-ventas-costos

pip install pandas numpy matplotlib seaborn

# Opcional: regenerar el dataset
python generar_dataset.py

jupyter notebook notebooks/analisis_ventas_costos.ipynb
```

---

## Herramientas

- Python 3.12
- pandas
- matplotlib / seaborn
- numpy
- Jupyter Notebook

---

**Alan Omelchenco** — [LinkedIn](https://linkedin.com/in/alanomelchenco) · alannomelchenco@gmail.com

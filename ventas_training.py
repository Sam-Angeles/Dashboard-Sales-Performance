import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. GENERACIÓN DE DATOS SINTÉTICOS
data = {
    'Vendedor': [f'Vendedor {i}' for i in range(1, 21)],
    'Region': np.random.choice(['Norte', 'Sur', 'Este', 'Oeste'], 20),
    'Horas_Capacitacion': np.random.randint(5, 45, 20),
    'Tagrisso_USD': np.random.randint(10000, 50000, 20),
    'Farxiga_USD': np.random.randint(8000, 40000, 20),
    'Symbicort_USD': np.random.randint(5000, 30000, 20)
}

df = pd.DataFrame(data)
df['Ventas_Totales'] = df['Tagrisso_USD'] + df['Farxiga_USD'] + df['Symbicort_USD']

# 2. CÁLCULO DE RELACIÓN (Correlación)
# Usando el coeficiente de Pearson para ver la relación técnica
correlacion = df['Horas_Capacitacion'].corr(df['Ventas_Totales'])

# 3. VISUALIZACIÓN: COMPARATIVA POR REGIÓN
plt.figure(figsize=(10, 6))
sns.barplot(data=df, x='Region', y='Ventas_Totales', estimator=sum, palette='viridis')
plt.title('Ventas Totales por Región')
plt.ylabel('Ventas en USD')
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.savefig('ventas_region.png')
plt.show()

# 4. GENERAR "ALERTA DE CAPACITACIÓN"
# Definimos "Bajas Ventas" como el 25% inferior del equipo
umbral_alerta = df['Ventas_Totales'].quantile(0.25)
alerta_training = df[df['Ventas_Totales'] < umbral_alerta][['Vendedor', 'Ventas_Totales', 'Horas_Capacitacion']]

print(f"--- ANÁLISIS DE RENDIMIENTO ---")
print(f"Relación Capacitación/Ventas (Correlación): {correlacion:.2f}")
print(f"\n--- ALERTAS: Vendedores que requieren refuerzo técnico ---")
print(alerta_training)

# 5. EXPORTAR RESULTADOS A EXCEL :)
df.to_excel("Reporte_Entrenamiento_Ventas.xlsx", index=False)
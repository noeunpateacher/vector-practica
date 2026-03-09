import streamlit as st
import math
import matplotlib.pyplot as plt
import numpy as np

# Configuración de la página
st.set_page_config(page_title="Calculadora de Vectores", layout="centered")

# Título y descripción
st.title("📐 Calculadora de Vectores 2D")
st.markdown("""
Esta aplicación permite sumar dos vectores **A** y **B** modificando sus componentes.
Se muestra el vector resultante **R = A + B**, su magnitud y su dirección.
Basado en el material de _Res_vectores1.pdf_.
""")

# Mostrar directrices en un expander
with st.expander("📘 Ver directrices del material"):
    st.markdown("""
    **I. Identificación y Notación de Vectores**
    - Los vectores se simbolizan con letras negritas, cursivas y flecha: $\\vec{A}$.
    - La magnitud se representa como $A$ o $|\\vec{A}|$.
    - Dos vectores son iguales si tienen misma magnitud y dirección.
    - El negativo de un vector tiene misma magnitud pero dirección opuesta: $-\\vec{A}$.

    **II. Suma y Resta de Vectores**
    - Se recomienda usar componentes: $A_x = A\\cos\\theta$, $A_y = A\\sin\\theta$.
    - La resultante: $R_x = A_x + B_x$, $R_y = A_y + B_y$.
    - Magnitud: $R = \\sqrt{R_x^2 + R_y^2}$.
    - Dirección: $\\theta = \\arctan(R_y/R_x)$, verificando el cuadrante.

    **III. Vectores Unitarios**
    - Un vector unitario tiene magnitud 1 y describe dirección: $\\hat{i}$, $\\hat{j}$, $\\hat{k}$.
    - Cualquier vector se escribe como $\\vec{A} = A_x \\hat{i} + A_y \\hat{j}$.
    """)

# Entrada de datos: dos columnas para los vectores A y B
col1, col2 = st.columns(2)

with col1:
    st.subheader("Vector $\\vec{A}$")
    Ax = st.number_input("$A_x$ (componente x)", value=0.0, step=0.1, format="%.2f")
    Ay = st.number_input("$A_y$ (componente y)", value=1.0, step=0.1, format="%.2f")

with col2:
    st.subheader("Vector $\\vec{B}$")
    Bx = st.number_input("$B_x$ (componente x)", value=2.0, step=0.1, format="%.2f")
    By = st.number_input("$B_y$ (componente y)", value=0.0, step=0.1, format="%.2f")

# Cálculo de la resultante
Rx = Ax + Bx
Ry = Ay + By

# Magnitud y ángulo
R_mag = math.sqrt(Rx**2 + Ry**2)
if R_mag == 0:
    ang_rad = 0
    ang_deg = 0
else:
    ang_rad = math.atan2(Ry, Rx)  # devuelve entre -π y π
    ang_deg = math.degrees(ang_rad)
    # Ajustar a 0-360 para mejor interpretación
    if ang_deg < 0:
        ang_deg += 360

# Mostrar resultados
st.subheader("📌 Vector Resultante $\\vec{R} = \\vec{A} + \\vec{B}$")
st.write(f"**Componentes:** $R_x = {Rx:.2f}$, $R_y = {Ry:.2f}$")
st.write(f"**Magnitud:** $|\\vec{{R}}| = \\sqrt{{{Rx:.2f}^2 + {Ry:.2f}^2}} = {R_mag:.2f}$")
st.write(f"**Dirección:** θ = {ang_deg:.2f}° (medido desde el eje +x)")

# Mostrar también como vector unitario
st.write(f"**Expresión en vectores unitarios:** $\\vec{{R}} = {Rx:.2f}\\hat{{i}} + {Ry:.2f}\\hat{{j}}$")

# Información del cuadrante
if Rx > 0 and Ry > 0:
    cuadrante = "I (noreste)"
elif Rx < 0 and Ry > 0:
    cuadrante = "II (noroeste)"
elif Rx < 0 and Ry < 0:
    cuadrante = "III (suroeste)"
elif Rx > 0 and Ry < 0:
    cuadrante = "IV (sureste)"
elif Rx == 0 and Ry > 0:
    cuadrante = "sobre el eje +y (norte)"
elif Rx == 0 and Ry < 0:
    cuadrante = "sobre el eje -y (sur)"
elif Ry == 0 and Rx > 0:
    cuadrante = "sobre el eje +x (este)"
elif Ry == 0 and Rx < 0:
    cuadrante = "sobre el eje -x (oeste)"
else:
    cuadrante = "origen"
st.write(f"**Cuadrante:** {cuadrante}")

# Representación gráfica
st.subheader("📊 Representación gráfica")

# Crear figura
fig, ax = plt.subplots(figsize=(6, 6))

# Definir origen
origen = [0, 0]

# Vectores: A, B y R
vecinos = [([Ax, Ay], 'r', '$\\vec{A}$'), ([Bx, By], 'b', '$\\vec{B}$'), ([Rx, Ry], 'g', '$\\vec{R}$')]

# Determinar límites del gráfico con margen
max_val = max(abs(Ax), abs(Ay), abs(Bx), abs(By), abs(Rx), abs(Ry)) * 1.2
if max_val == 0:
    max_val = 1  # evitar gráfico vacío
ax.set_xlim(-max_val, max_val)
ax.set_ylim(-max_val, max_val)
ax.axhline(0, color='black', linewidth=0.5)
ax.axvline(0, color='black', linewidth=0.5)
ax.grid(True, linestyle='--', alpha=0.7)

# Dibujar flechas
for vec, color, label in vecinos:
    if vec[0] != 0 or vec[1] != 0:
        ax.quiver(0, 0, vec[0], vec[1], angles='xy', scale_units='xy', scale=1, color=color, label=label)

ax.legend()
ax.set_aspect('equal')
ax.set_xlabel("Eje x")
ax.set_ylabel("Eje y")
ax.set_title("Suma de vectores")

st.pyplot(fig)

# Explicación adicional
st.markdown("---")
st.markdown("**Nota:** El ángulo se calcula con `atan2(Ry, Rx)` para obtener el cuadrante correcto. Si el vector resultante es cero, la dirección no está definida.")

# Opción para ver la resta
st.markdown("### 🔄 Resta de vectores $\\vec{A} - \\vec{B}$")
if st.checkbox("Mostrar también la resta"):
    Rx_rest = Ax - Bx
    Ry_rest = Ay - By
    R_rest_mag = math.sqrt(Rx_rest**2 + Ry_rest**2)
    if R_rest_mag == 0:
        ang_rest_deg = 0
    else:
        ang_rest_rad = math.atan2(Ry_rest, Rx_rest)
        ang_rest_deg = math.degrees(ang_rest_rad)
        if ang_rest_deg < 0:
            ang_rest_deg += 360
    st.write(f"**$\\vec{{A}} - \\vec{{B}} = ({Rx_rest:.2f})\\hat{{i}} + ({Ry_rest:.2f})\\hat{{j}}$**")
    st.write(f"Magnitud: {R_rest_mag:.2f}, Ángulo: {ang_rest_deg:.2f}°")


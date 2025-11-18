import streamlit as st
import random
import numpy as np

# Configuración de la página
st.set_page_config(
    page_title="Entrenador de Memoria",
    page_icon="🧠",
    layout="centered"
)

# Título principal
st.title("🧠 Entrenador de Memoria")
st.markdown("---")

# Inicializar session_state
if 'numero_generado' not in st.session_state:
    st.session_state.numero_generado = None
if 'matriz_generada' not in st.session_state:
    st.session_state.matriz_generada = None
if 'posiciones_marcadas' not in st.session_state:
    st.session_state.posiciones_marcadas = []

# ==================== EJERCICIO 1: NÚMERO ALEATORIO ====================
st.header("📊 Ejercicio 1: Memorizar Número")

col1, col2 = st.columns(2)

with col1:
    cantidad_digitos = st.number_input(
        "¿Cuántos dígitos?",
        min_value=2,
        max_value=15,
        value=5,
        step=1,
        key="digitos"
    )

with col2:
    if st.button("🎲 Generar Número", use_container_width=True):
        # Generar número aleatorio
        numero = ''.join([str(random.randint(0, 9)) for _ in range(cantidad_digitos)])
        st.session_state.numero_generado = numero

# Mostrar el número generado
if st.session_state.numero_generado:
    st.success("✅ Número generado:")
    st.markdown(f"## {st.session_state.numero_generado}")
    st.info("💡 Memoriza este número. Lo necesitarás más tarde.")

# Verificación del número
st.subheader("🔍 Verificar Número")
respuesta_numero = st.text_input(
    "Introduce el número que memorizaste:",
    key="input_numero"
)

if st.button("✔️ Verificar Número", use_container_width=True):
    if st.session_state.numero_generado is None:
        st.warning("⚠️ Primero debes generar un número.")
    elif respuesta_numero == st.session_state.numero_generado:
        st.success("🎉 ¡CORRECTO! Excelente memoria.")
    else:
        st.error(f"❌ Incorrecto. El número era: {st.session_state.numero_generado}")

st.markdown("---")

# ==================== EJERCICIO 2: MATRIZ ====================
st.header("🎯 Ejercicio 2: Memorizar Matriz")

col3, col4 = st.columns(2)

with col3:
    tamano_matriz = st.number_input(
        "Tamaño de la matriz (NxN)",
        min_value=2,
        max_value=10,
        value=4,
        step=1,
        key="tamano"
    )

with col4:
    cantidad_marcadas = st.number_input(
        "¿Cuántas casillas marcar?",
        min_value=1,
        max_value=tamano_matriz**2,
        value=min(5, tamano_matriz**2),
        step=1,
        key="marcadas"
    )

if st.button("🎲 Generar Matriz", use_container_width=True):
    # Crear matriz vacía
    matriz = np.zeros((tamano_matriz, tamano_matriz), dtype=int)
    
    # Generar posiciones aleatorias únicas
    total_casillas = tamano_matriz ** 2
    posiciones_planas = random.sample(range(total_casillas), cantidad_marcadas)
    
    # Convertir posiciones planas a coordenadas (fila, columna)
    posiciones = []
    for pos in posiciones_planas:
        fila = pos // tamano_matriz
        columna = pos % tamano_matriz
        matriz[fila][columna] = 1
        posiciones.append((fila, columna))
    
    st.session_state.matriz_generada = matriz
    st.session_state.posiciones_marcadas = posiciones

# Mostrar la matriz generada
if st.session_state.matriz_generada is not None:
    st.success("✅ Matriz generada:")
    
    # Crear visualización de la matriz con HTML/CSS
    matriz = st.session_state.matriz_generada
    tamano = len(matriz)
    
    # Estilo CSS para la matriz
    cell_size = min(50, 400 // tamano)  # Ajustar tamaño según dimensión
    
    html_matriz = f"""
    <style>
        .matriz-container {{
            display: inline-block;
            border: 2px solid #333;
            background-color: #f0f0f0;
            padding: 10px;
            border-radius: 8px;
        }}
        .matriz-grid {{
            display: grid;
            grid-template-columns: repeat({tamano}, {cell_size}px);
            gap: 2px;
        }}
        .celda {{
            width: {cell_size}px;
            height: {cell_size}px;
            border: 1px solid #666;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: bold;
        }}
        .celda-vacia {{
            background-color: white;
        }}
        .celda-marcada {{
            background-color: #4CAF50;
            color: white;
        }}
    </style>
    <div class="matriz-container">
        <div class="matriz-grid">
    """
    
    for i in range(tamano):
        for j in range(tamano):
            if matriz[i][j] == 1:
                html_matriz += f'<div class="celda celda-marcada">✓</div>'
            else:
                html_matriz += f'<div class="celda celda-vacia"></div>'
    
    html_matriz += """
        </div>
    </div>
    """
    
    st.markdown(html_matriz, unsafe_allow_html=True)
    st.info("💡 Memoriza las posiciones marcadas (✓). Las necesitarás más tarde.")

# Verificación de la matriz
st.subheader("🔍 Verificar Matriz")
st.write("Introduce las posiciones marcadas (fila, columna). Ejemplo: 0,1 para fila 0, columna 1")
st.caption("⚠️ Las filas y columnas empiezan desde 0")

respuesta_matriz = st.text_area(
    "Posiciones (una por línea):",
    placeholder="0,1\n1,3\n2,0",
    height=100,
    key="input_matriz"
)

if st.button("✔️ Verificar Matriz", use_container_width=True):
    if st.session_state.matriz_generada is None:
        st.warning("⚠️ Primero debes generar una matriz.")
    else:
        try:
            # Parsear respuesta del usuario
            lineas = respuesta_matriz.strip().split('\n')
            respuesta_posiciones = []
            for linea in lineas:
                if linea.strip():
                    fila, columna = map(int, linea.strip().split(','))
                    respuesta_posiciones.append((fila, columna))
            
            # Convertir a sets para comparar sin importar el orden
            posiciones_correctas = set(st.session_state.posiciones_marcadas)
            posiciones_usuario = set(respuesta_posiciones)
            
            if posiciones_correctas == posiciones_usuario:
                st.success("🎉 ¡CORRECTO! Recordaste todas las posiciones.")
            else:
                st.error("❌ Incorrecto.")
                st.write("**Posiciones correctas:**", sorted(st.session_state.posiciones_marcadas))
                st.write("**Tus respuestas:**", sorted(respuesta_posiciones))
                
                # Mostrar diferencias
                faltantes = posiciones_correctas - posiciones_usuario
                extras = posiciones_usuario - posiciones_correctas
                
                if faltantes:
                    st.warning(f"Te faltaron: {sorted(faltantes)}")
                if extras:
                    st.warning(f"Posiciones incorrectas: {sorted(extras)}")
        
        except Exception as e:
            st.error("❌ Error al procesar tu respuesta. Asegúrate de usar el formato correcto (fila,columna)")

st.markdown("---")
st.caption("💪 Entrena tu memoria todos los días. Recuerda verificar una hora después y al final del día.")

# configuracion.py
import streamlit as st

def aplicar_tema():
    """Aplica la configuracion de tema actual"""
    config = st.session_state.get('config', {})
    tema = config.get('tema', 'Claro')
    
    if tema == 'Oscuro':
        st.markdown("""
        <style>
        .stApp {
            background-color: #0e1117;
        }
        .main-header {
            background-color: #1e1e1e;
            padding: 1rem;
            border-radius: 5px;
            margin-bottom: 1rem;
        }
        .stButton > button {
            background-color: #2d2d2d;
            color: white;
            border: 1px solid #444;
        }
        .stButton > button:hover {
            background-color: #3d3d3d;
            border-color: #666;
        }
        .stTextInput > div > div > input {
            background-color: #1e1e1e;
            color: white;
            border-color: #444;
        }
        .stNumberInput > div > div > input {
            background-color: #1e1e1e;
            color: white;
            border-color: #444;
        }
        .stSelectbox > div > div {
            background-color: #1e1e1e;
            color: white;
        }
        .stMarkdown {
            color: #e0e0e0;
        }
        </style>
        """, unsafe_allow_html=True)
    
    elif tema == 'Personalizado':
        color_primario = config.get('color_primario', '#4CAF50')
        st.markdown(f"""
        <style>
        .stButton > button {{
            background-color: {color_primario};
            border-color: {color_primario};
        }}
        .stButton > button:hover {{
            background-color: {color_primario}dd;
            border-color: {color_primario};
        }}
        </style>
        """, unsafe_allow_html=True)

def configuracion_inicial():
    """Inicializa la configuracion en session_state si no existe"""
    if 'config' not in st.session_state:
        st.session_state.config = {
            'tema': 'Claro',
            'color_primario': '#4CAF50',
            'fuente': 'Normal',
            'animaciones': True,
            'notificaciones': True,
            'sonidos': False,
            'idioma': 'Español',
            'auto_guardar': True,
            'mostrar_historial': 5,
            'precision_decimales': 2,
            'tamaño_botones': 'Mediano',
            'vista': 'Normal'
        }

def mostrar_configuracion():
    """Muestra la interfaz de configuracion"""
    st.title("Configuración del Sistema")
    st.markdown("---")
    
    # Tabs para organizar las opciones
    tab_general, tab_visual, tab_avanzado = st.tabs([
        "General", 
        "Apariencia", 
        "Funcionalidad"
    ])
    
    with tab_general:
        st.subheader("Preferencias Generales")
        
        col1, col2 = st.columns(2)
        
        with col1:
            idioma = st.selectbox(
                "Idioma de la interfaz",
                ["Español", "Inglés", "Portugués"],
                index=["Español", "Inglés", "Portugués"].index(st.session_state.config['idioma'])
            )
            st.session_state.config['idioma'] = idioma
            
            notificaciones = st.checkbox(
                "Activar notificaciones", 
                value=st.session_state.config['notificaciones']
            )
            st.session_state.config['notificaciones'] = notificaciones
            
            auto_guardar = st.checkbox(
                "Guardar configuración automáticamente", 
                value=st.session_state.config['auto_guardar']
            )
            st.session_state.config['auto_guardar'] = auto_guardar
        
        with col2:
            sonidos = st.checkbox(
                "Activar sonidos", 
                value=st.session_state.config['sonidos']
            )
            st.session_state.config['sonidos'] = sonidos
            
            animaciones = st.checkbox(
                "Activar animaciones", 
                value=st.session_state.config['animaciones']
            )
            st.session_state.config['animaciones'] = animaciones
    
    with tab_visual:
        st.subheader("Configuración Visual")
        
        col1, col2 = st.columns(2)
        
        with col1:
            tema = st.selectbox(
                "Tema de la aplicación",
                ["Claro", "Oscuro", "Personalizado"],
                index=["Claro", "Oscuro", "Personalizado"].index(st.session_state.config['tema'])
            )
            st.session_state.config['tema'] = tema
            
            if tema == "Personalizado":
                color_primario = st.color_picker(
                    "Color principal",
                    st.session_state.config['color_primario']
                )
                st.session_state.config['color_primario'] = color_primario
        
        with col2:
            fuente = st.select_slider(
                "Tamaño de fuente",
                options=["Pequeño", "Normal", "Grande"],
                value=st.session_state.config['fuente']
            )
            st.session_state.config['fuente'] = fuente
            
            tamaño_botones = st.select_slider(
                "Tamaño de botones",
                options=["Pequeño", "Mediano", "Grande"],
                value=st.session_state.config['tamaño_botones']
            )
            st.session_state.config['tamaño_botones'] = tamaño_botones
        
        # Vista previa
        st.markdown("---")
        st.subheader("Vista Previa")
        
        col_v1, col_v2, col_v3 = st.columns(3)
        with col_v1:
            st.button("Botón de ejemplo", use_container_width=True)
        with col_v2:
            st.info("Mensaje informativo")
        with col_v3:
            st.success("Mensaje de éxito")
    
    with tab_avanzado:
        st.subheader("Configuración Avanzada")
        
        col1, col2 = st.columns(2)
        
        with col1:
            mostrar_historial = st.slider(
                "Número de operaciones en historial",
                min_value=1,
                max_value=20,
                value=st.session_state.config['mostrar_historial']
            )
            st.session_state.config['mostrar_historial'] = mostrar_historial
            
            precision = st.select_slider(
                "Decimales en cálculos",
                options=[0, 1, 2, 3, 4],
                value=st.session_state.config['precision_decimales']
            )
            st.session_state.config['precision_decimales'] = precision
        
        with col2:
            vista = st.selectbox(
                "Vista predeterminada",
                ["Normal", "Compacta", "Amplia"],
                index=["Normal", "Compacta", "Amplia"].index(st.session_state.config['vista'])
            )
            st.session_state.config['vista'] = vista
        
        st.markdown("---")
        
        col_btn1, col_btn2 = st.columns(2)
        
        with col_btn1:
            if st.button("Restablecer valores predeterminados", use_container_width=True):
                st.session_state.config = {
                    'tema': 'Claro',
                    'color_primario': '#4CAF50',
                    'fuente': 'Normal',
                    'animaciones': True,
                    'notificaciones': True,
                    'sonidos': False,
                    'idioma': 'Español',
                    'auto_guardar': True,
                    'mostrar_historial': 5,
                    'precision_decimales': 2,
                    'tamaño_botones': 'Mediano',
                    'vista': 'Normal'
                }
                st.success("Configuración restablecida correctamente")
                st.rerun()
        
        with col_btn2:
            if st.button("Exportar configuración", use_container_width=True):
                st.json(st.session_state.config)
    
    st.markdown("---")
    
    # Botón principal de guardado
    if st.button("Guardar todos los cambios", type="primary", use_container_width=True):
        if st.session_state.config['auto_guardar']:
            st.success("Configuración guardada automáticamente")
        else:
            st.success("Configuración guardada correctamente")
        st.balloons()

def obtener_configuracion():
    """Retorna la configuración actual"""
    return st.session_state.get('config', {})

def actualizar_configuracion(clave, valor):
    """Actualiza un valor específico de configuración"""
    if 'config' in st.session_state:
        st.session_state.config[clave] = valor
        if st.session_state.config['auto_guardar']:
            return True
    return False
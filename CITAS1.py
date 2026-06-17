import streamlit as st
import datetime
import json
import os

# 1. Configuración de la página
st.set_page_config(page_title="Sú - Susan Alanoca", page_icon="💖", layout="centered")

DB_FILE = r"C:\Users\susan\citas_pestanas.json"
SERVICIOS = {
    "Extensiones Clásicas (S/. 60)": 60,
    "Extensiones Híbridas (S/. 70)": 70,
    "Extensiones Volumen (S/. 80)": 80,
    "Extensiones Mega Volumen (S/. 90)": 90,
    "Extensiones Wispi o Anime (S/. 100)": 100,
    "Lifting de Pestañas (S/. 40)": 40,
    "Laminado de Cejas (S/. 30)": 30,
    "Tinturado de Cejas - Henna (S/. 30)": 30
}
TURNOS = ["09:00 AM", "03:00 PM"]

def cargar_citas():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def guardar_cita(nueva_cita):
    citas = cargar_citas()
    citas.append(nueva_cita)
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(citas, f, indent=4, ensure_ascii=False)

lista_citas = cargar_citas()

# 2. INYECCIÓN DE FUERZA BRUTA PARA EL COLOR (HTML + CSS TOTAL)
# Esto envuelve la página en un bloque rosado sin importar la versión de Streamlit
st.markdown("""
    <style>
    /* Intento directo al contenedor principal */
    [data-testid="stAppViewContainer"] {
        background-color: #FFF0F5 !important;
    }
    [data-testid="stHeader"] {
        background-color: rgba(0,0,0,0) !important;
    }
    /* Estilo para los textos */
    .titulo-gold {
        color: #D4AF37;
        text-align: center;
        font-family: 'Arial Black', sans-serif;
        margin-bottom: 0px;
    }
    .subtitulo {
        text-align: center;
        font-size: 1.1em;
        font-style: italic;
        color: #666;
    }
    </style>
""", unsafe_allow_html=True)

# --- CONTENIDO VISUAL ---

st.markdown("<h1 class='titulo-gold'>✨ Sú ✨</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitulo'>Susan Alanoca - Lash Studio</p>", unsafe_allow_html=True)
st.write("---")

modo = st.sidebar.radio("Navegación", ["Portal de Clientes (Reservas)", "👑 Mi Agenda (Solo Susan)"])

if modo == "Portal de Clientes (Reservas)":
    st.markdown("<h3 style='color: #D4AF37;'>📅 Reserva tu Cita Online</h3>", unsafe_allow_html=True)
    st.write("Separa tu espacio fácilmente. ¡Recuerda que tienes **10% de descuento** en tu primera visita! 💖")
    
    nombre = st.text_input("Introduce tu Nombre y Apellido:")
    celular = st.text_input("Número de Celular:")
    
    servicio_seleccionado = st.selectbox("¿Qué servicio deseas realizarte?", list(SERVICIOS.keys()))
    fecha_seleccionada = st.date_input("Selecciona el día de tu cita:", min_value=datetime.date.today())
    
    dia_semana = fecha_seleccionada.weekday()
    if dia_semana not in [1, 2, 3, 4]:
        st.error("⚠️ Atendemos de Martes a Viernes. Por favor, selecciona otro día en el calendario.")
        es_valido = False
    else:
        es_valido = True

    turno_seleccionado = st.selectbox("Selecciona el horario disponible:", TURNOS)
    
    turno_ocupado = False
    for cita in lista_citas:
        if cita["fecha"] == str(fecha_seleccionada) and cita["turno"] == turno_seleccionado:
            turno_ocupado = True
            break
            
    if turno_ocupado:
        st.warning(f"⏳ El turno de las {turno_seleccionado} para el día {fecha_seleccionada} ya está reservado. ¡Elige el otro horario, linda!")
        es_valido = False

    if st.button("✨ Confirmar y Reservar Cita ✨"):
        if not nombre or not celular:
            st.error("❌ Por favor, ingresa tu nombre y celular.")
        elif not es_valido:
            st.error("❌ Verifica el día o el horario antes de reservar.")
        else:
            nueva_cita = {
                "nombre": nombre,
                "celular": celular,
                "servicio": servicio_seleccionado,
                "fecha": str(fecha_seleccionada),
                "turno": turno_seleccionado,
                "fecha_registro": str(datetime.datetime.now())
            }
            guardar_cita(nueva_cita)
            
            st.success(f"🎉 ¡Perfecto {nombre}! Tu espacio ha sido reservado.")
            st.balloons()
            
            # LINK DIRECTO A TU WHATSAPP BUSINESS
            link_whatsapp_directo = "https://wa.me/message/MTOOXPBQWZHFP1"
            
            st.markdown(f"""
                <div style='background-color: #E8F5E9; padding: 15px; border-radius: 10px; border-left: 5px solid #2E7D32; text-align: center; margin-top: 15px;'>
                    <p style='color: #2E7D32; font-weight: bold; margin-bottom: 5px;'>ÚLTIMO PASO OBLIGATORIO:</p>
                    <p style='color: #333; font-size: 0.95em;'>Haz clic abajo para enviarme un mensaje directo a mi WhatsApp Business y confirmar la asistencia de tu cita. ✨</p>
                    <a href='{link_whatsapp_directo}' target='_blank' style='background-color: #25D366; color: white; padding: 12px 25px; text-decoration: none; border-radius: 5px; font-weight: bold; display: inline-block; margin-top: 5px;'>💬 Confirmar por WhatsApp</a>
                </div>
            """, unsafe_allow_html=True)

elif modo == "👑 Mi Agenda (Solo Susan)":
    st.markdown("<h3 style='color: #D4AF37;'>👑 Control de Citas Registradas</h3>", unsafe_allow_html=True)
    
    if len(lista_citas) == 0:
        st.info("Aún no hay citas registradas.")
    else:
        for idx, cita in enumerate(lista_citas):
            with st.expander(f"📅 {cita['fecha']} - {cita['turno']} | {cita['nombre']}"):
                st.write(f"**Servicio:** {cita['servicio']}")
                st.write(f"**WhatsApp:** {cita['celular']}")
                st.write(f"**Registrado el:** {cita['fecha_registro']}")
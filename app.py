import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="IA y Motivación Escolar",
    page_icon="🤖",
    layout="wide"
)

# ---------- ESTILOS CSS MAXIMALISTAS ----------
st.markdown("""
<style>

body {
    background: linear-gradient(135deg,#ff9a9e,#fad0c4,#fbc2eb,#a6c1ee);
}

.main-title{
    font-size:40px;
    font-weight:800;
    color:#1f1f1f;
}

.quote{
    text-align:right;
    font-style:italic;
    font-size:18px;
}

.article-box{
    background: linear-gradient(145deg,#ffffff,#f3f6ff);
    padding:40px;
    border-radius:25px;
    border:3px solid #7c8cff;
    box-shadow:0px 10px 30px rgba(0,0,0,0.2);
    font-size:18px;
    line-height:1.7;
}

.section-title{
    font-size:24px;
    font-weight:700;
    color:#4a3aff;
}

.ref-box{
    background:#ffffff;
    padding:25px;
    border-radius:20px;
    border-left:8px solid #ff4b4b;
    box-shadow:0px 6px 15px rgba(0,0,0,0.15);
}

.date{
    font-weight:600;
    font-size:16px;
}

</style>
""", unsafe_allow_html=True)

# ---------- FECHA ----------
fecha = datetime.now().strftime("%d %B %Y")
st.markdown(f"<div class='date'>📅 {fecha}</div>", unsafe_allow_html=True)

# ---------- TITULO Y FRASE ----------
col1, col2 = st.columns([2,1])

with col1:
    st.markdown(
        "<div class='main-title'>🤖📚 Inteligencia artificial en las escuelas: ¿motivación o desmotivación?</div>",
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        "<div class='quote'>“¡Ten el valor de servirte de tu propia razón!” – Immanuel Kant</div>",
        unsafe_allow_html=True
    )

st.markdown("---")

# ---------- ARTÍCULO ----------
st.markdown("""
<div class='article-box'>

<h3>El Motor Invisible: Cómo la Inteligencia Artificial está Redefiniendo las Ganas de Aprender</h3>

Durante décadas, el aula de clases ha sido un escenario de batalla silenciosa contra la apatía. El modelo tradicional, diseñado bajo una lógica de "talla única", a menudo dejaba a los estudiantes sintiéndose como piezas de un engranaje, movidos más por la presión de las calificaciones o el miedo al fracaso que por un interés genuino. 

Hasta hace poco, la psicología educativa sugería que la motivación era un rasgo casi fijo: o el alumno tenía curiosidad, o no la tenía. Sin embargo, una nueva frontera científica está emergiendo, donde la Inteligencia Artificial (IA) no solo actúa como una herramienta de consulta, sino como un sofisticado soporte emocional y psicológico que podría encender la chispa del aprendizaje autónomo.

<h3>El Trípode de la Motivación Humana</h3>

Para entender este cambio, debemos mirar hacia la Teoría de la Autodeterminación. Esta brújula psicológica nos dice que los seres humanos florecemos cuando se satisfacen tres necesidades básicas:

<ul>
<li><b>Autonomía</b>: sentir que somos dueños de nuestras decisiones.</li>
<li><b>Competencia</b>: sentir que somos capaces de superar retos.</li>
<li><b>Relación</b>: sentirnos conectados con otros.</li>
</ul>

Investigadores como Galindo-Domínguez han encontrado que la IA puede funcionar como un andamiaje dinámico: un tutor que ajusta la dificultad de los problemas al nivel del estudiante, promoviendo una sensación constante de logro.

<h3>La IA como Espejo de Nuestras Habilidades</h3>

La IA educativa permite retroalimentación inmediata. En lugar de esperar días para recibir la corrección de un examen, los estudiantes obtienen respuestas en tiempo real. 

Esto fortalece la autorregulación y transforma la motivación externa —estudiar por obligación— en una motivación más profunda.

<h3>Un Futuro de Personalización Extrema</h3>

La investigación internacional muestra que la IA puede reducir tareas repetitivas, prevenir plagio y permitir que docentes y estudiantes se concentren en habilidades más complejas como el pensamiento crítico y la creatividad.

La verdadera revolución no depende de qué tan potente sea el algoritmo, sino de qué tan bien logre satisfacer nuestra necesidad humana de sentirnos capaces, autónomos y conectados.

Al final, la tecnología más avanzada es aquella que nos ayuda a redescubrir algo profundamente humano: el deseo de aprender.

</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ---------- REFERENCIAS ----------
st.markdown("<div class='section-title'>📚 Referencias bibliográficas</div>", unsafe_allow_html=True)

referencias = {
"Annamalai et al. (2025) – Motivación para usar ChatGPT":
"""Investiga los factores que determinan la motivación de estudiantes universitarios para el uso continuo de ChatGPT en el aprendizaje del inglés en Malasia.

Teorías: Teoría de la Autodeterminación modificada y Teoría Cognitiva Social.

Metodología: Encuesta transversal online a 324 estudiantes analizada mediante PLS-SEM.

Gaps: Falta de análisis longitudinal y de moderadores como edad o género.""",

"Caratiquit & Caratiquit (2023) – ChatGPT como apoyo académico":
"""Analiza cómo el uso de ChatGPT influye en el rendimiento académico de estudiantes.

La motivación de aprendizaje actúa como variable mediadora entre el uso de la herramienta y el desempeño académico.""",

"Castro et al. (2025) – Personalización del aprendizaje con IA":
"""Analiza el impacto de la IA en la personalización del aprendizaje en estudiantes de bachillerato en Ecuador.

Metodología cuantitativa con diseño no experimental transversal.

Gaps: desafíos de equidad digital, ética de datos y formación docente.""",

"Galindo-Domínguez et al. (2025) – Motivación en adolescentes":
"""Estudio longitudinal de 7 meses con 50 estudiantes que analiza cómo una asignatura de IA influye en la motivación intrínseca.

Limitaciones: muestra pequeña y falta de grupo de control.""",

"García-Allén et al. (2025) – IA generativa y aprendizaje de idiomas":
"""Explora el impacto de herramientas de IA generativa en la motivación y competencia comunicativa en estudiantes universitarios.

Metodología de métodos mixtos con encuestas Likert y reflexiones abiertas.""",

"Imran et al. (2025) – Aprendizaje personalizado":
"""Diseño cuasiexperimental con grupo control que evalúa cómo sistemas adaptativos de IA influyen en motivación y rendimiento académico.""",

"Li et al. (2025) – Redes de motivación para aprender IA":
"""Analiza la estructura de redes motivacionales desde la perspectiva de la Teoría de la Autodeterminación para comprender cómo se conectan los distintos tipos de motivación al aprender IA.""",

"Mohamed et al. (2025) – IA en facultades de educación":
"""Encuesta a 455 estudiantes en cuatro países que examina el potencial de la IA para mejorar motivación y aprendizaje en carreras de educación."""
}

seleccion = st.selectbox(
"Selecciona un artículo para ver su resumen:",
list(referencias.keys())
)

st.markdown(
f"<div class='ref-box'>{referencias[seleccion]}</div>",
unsafe_allow_html=True
)

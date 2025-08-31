import clips
import tkinter as tk
from tkinter import ttk

# SISTEMA EXPERTO 

sistemaExperto = clips.Environment()
sistemaExperto.clear()

reglaFlexiones = ("(defrule Flexiones (SUPERIOR)(BASICO)(PECHO) => (assert(msgFlexiones)))")
reglaPressBanca = ("(defrule PressBanca (SUPERIOR)(AVANZADO)(PECHO) => (assert(msgPressBanca)))")
reglaDominadas = ("(defrule Dominadas (SUPERIOR)(BASICO)(ESPALDA) => (assert(msgDominadas)))")
reglaRemo = ("(defrule Remo (SUPERIOR)(AVANZADO)(ESPALDA) => (assert(msgRemo)))")
reglaSentadillas = ("(defrule Sentadillas (INFERIOR)(BASICO)(CUADRICEPS) => (assert(msgSentadillas)))")
reglaPrensa = ("(defrule Prensa (INFERIOR)(AVANZADO)(CUADRICEPS) => (assert(msgPrensa)))")
reglaElevacionTalon = ("(defrule ElevacionTalon (INFERIOR)(BASICO)(PANTORRILLA) => (assert(msgElevacionTalon)))")
reglaFlexion = ("(defrule Flexion (INFERIOR)(AVANZADO)(PANTORRILLA) => (assert(msgGemelos)))")

sistemaExperto.build(reglaFlexiones)
sistemaExperto.build(reglaPressBanca)
sistemaExperto.build(reglaDominadas)
sistemaExperto.build(reglaRemo)
sistemaExperto.build(reglaSentadillas)
sistemaExperto.build(reglaPrensa)
sistemaExperto.build(reglaElevacionTalon)
sistemaExperto.build(reglaFlexion)

def accion_sistema():
    val_radio = radio.get()
    val_combo_seccion = combo_seccion.get()
    val_combo_musculo = combo_musculo.get()

    if val_radio == "basico":
        sistemaExperto.assert_string('(BASICO)')
    elif val_radio == "avanzado":
        sistemaExperto.assert_string('(AVANZADO)')

    if val_combo_seccion == "TREN SUPERIOR":
        sistemaExperto.assert_string('(SUPERIOR)')
    elif val_combo_seccion == "TREN INFERIOR":
        sistemaExperto.assert_string('(INFERIOR)')

    if val_combo_musculo == "PECHO":
        sistemaExperto.assert_string('(PECHO)')
    elif val_combo_musculo == "ESPALDA":
        sistemaExperto.assert_string('(ESPALDA)')

    if val_combo_musculo == "CUADRICEPS":
        sistemaExperto.assert_string('(CUADRICEPS)')
    elif val_combo_musculo == "PANTORRILLA":
        sistemaExperto.assert_string('(PANTORRILLA)')

    for ac in sistemaExperto.activations():
        print(ac)

    sistemaExperto.run()

    for fact in sistemaExperto.facts():
        print(fact)

    mensaje = ""
    for fact in sistemaExperto.facts():
        factString = str(fact)
        if "msgFlexiones" in factString:
            mensaje = ("Si tu objetivo es fortalecer el pecho con un ejercicio "
                       "básico, te recomiendo iniciar con flexiones de pecho "
                       "Comienza realizando 3 series de 8 a 12 repeticiones, asegurando "
                       "una técnica adecuada: espalda recta, manos alineadas al nivel del "
                       "pecho y movimientos controlados en todo momento, cuando te resulte facil "
                       "agrega mas repeticiones y cuando consigas realizar más de 15 repeticiones por "
                       "serie con facilidad, puedes aumentar la dificultad usando variantes como colocar "
                       "los pies en una superficie elevada o agregando peso ")
        if "msgPressBanca" in factString:
            mensaje = ("Si quieres llevar tu entrenamiento de pecho al siguiente nivel, el press de "
                       "banca con peso debe ser uno de tus movimientos principales. Comienza con una carga "
                       "que te permita mantener la técnica correcta: pies firmes en el suelo, espalda apoyada "
                       "en el banco, agarre seguro de la barra y controla cada repetición sin prisa ni impulso, "
                       "a medida que ganes confianza y fortaleza, incrementa progresivamente tanto el número de "
                       "repeticiones como el peso, siempre escuchando a tu cuerpo. Esta progresión controlada no "
                       "solo potenciará la hipertrofia del pecho, sino que también desarrollará hombros y tríceps, "
                       "mejorando tu rendimiento general en otros ejercicios.")
        if "msgDominadas" in factString:
            mensaje = ("Si quieres tu entrenamiento de espalda en un nivel basico, incorpora "
                       "dominadas en tu rutina. Comienza trabajando con un número de repeticiones que domines con "
                       "buena técnica y, a medida que progreses, incrementa gradualmente las repeticiones. Cuando ya "
                       "te sientas fuerte con tu propio peso, desafíate agregando resistencia extra mediante lastre o "
                       "bandas elásticas.")
        if "msgRemo" in factString:
            mensaje = ("Si deseas realizar un ejercicio avanzado para espalda, ve a una maquina donde puedas realizar "
                       "remo con barra, empieza con 3–4 series de 8–12 repeticiones con buena técnica y control de la escápula. "
                       "Cuando domines el movimiento y completes todas las series dejando 1–2 repeticiones en reserva, aumenta el "
                       "peso o las repeticiones para seguir progresando y fortalecer más la zona dorsal.")
        if "msgSentadillas" in factString:
            mensaje = ("Si deseas realizar un ejercicio básico para piernas, ve a tren inferior y elige sentadillas; realiza "
                       "sentadillas con peso corporal en 3–4 series de 10–15 repeticiones, asegurando una buena técnica con la columna "
                       "neutra y las rodillas alineadas con los pies. Cuando domines el movimiento y completes todas las series dejando 1–2 "
                       "repeticiones en reserva, añade peso progresivamente con barra o mancuernas para aumentar la fuerza y músculo en las piernas.")
        if "msgPrensa" in factString:
            mensaje = ("Si deseas un entrenamiento avanzado para piernas, ve a tren inferior y elige prensa; realiza prensa de piernas "
                       "en 4–5 series de 6–10 repeticiones con carga alta, manteniendo control en todo el rango de movimiento y activando el core "
                       "para estabilidad. Cuando completes las series dejando 1 repetición en reserva, aumenta progresivamente el peso o la cantidad "
                       "de repeticiones para seguir ganando fuerza y potencia en las piernas.")
        if "msgElevacionTalon" in factString:
            mensaje = ("Si deseas un ejercicio básico para pantorrillas, ve a tren inferior y elige elevación de talones; realiza elevaciones "
                       "de talón de pie en 3–4 series de 12–15 repeticiones, asegurando un control total del movimiento y una pausa breve en la "
                       "contracción máxima. Cuando domines el ejercicio y completes las series dejando 1–2 repeticiones en reserva, puedes aumentar "
                       "la dificultad añadiendo peso con mancuernas o usando una máquina específica para elevación de talones.")
        if "msgGemelos" in factString:
            mensaje = ("Si deseas un entrenamiento avanzado para pantorrillas, ve a tren inferior y elige saltos pliométricos o salto con cuerda; "
                       "realiza 4–5 series de 15–20 saltos, enfocándote en el impulso potente desde las puntas de los pies y la absorción controlada al "
                       "aterrizar. Este ejercicio mejora la explosividad, resistencia muscular y coordinación, y al dominarlo puedes aumentar la velocidad "
                       "o usar pesos ligeros en los tobillos para intensificar el entrenamiento.")

    label_mensaje.config(text=mensaje)
    sistemaExperto.reset()


# DISEÑO DE VENTANA 
ventana = tk.Tk()
ventana.title("PLAN DEPORTIVO PERSONALIZADO")
ventana.geometry("880x520")
ventana.minsize(860, 500)

style = ttk.Style(ventana)
try:
    style.theme_use("clam")
except Exception:
    pass  

LIGHT = {
    "BG": "#F7F7F9",
    "CARD": "#FFFFFF",
    "TEXT": "#111827",
    "SUBTEXT": "#4B5563",
    "BORDER": "#E5E7EB",
    "PRIMARY": "#0F62FE",
    "PRIMARY_HOVER": "#0043CE"
}
DARK = {
    "BG": "#0B1220",
    "CARD": "#0F172A",
    "TEXT": "#E5E7EB",
    "SUBTEXT": "#9CA3AF",
    "BORDER": "#1F2937",
    "PRIMARY": "#60A5FA",
    "PRIMARY_HOVER": "#3B82F6"
}

current_theme = "light"
PALETTE = LIGHT

def apply_palette(p):
    ventana.configure(bg=p["BG"])
    base_font = ("Segoe UI", 10)
    title_font = ("Segoe UI Semibold", 24)

    style.configure(".", font=base_font, foreground=p["TEXT"])
    style.configure("TLabel", background=p["BG"], foreground=p["TEXT"])
    style.configure("TRadiobutton", background=p["BG"], foreground=p["TEXT"])

    style.configure("Primary.TButton",
                    background=p["PRIMARY"], foreground="#FFFFFF",
                    padding=8, relief="flat")
    style.map("Primary.TButton",
              background=[("active", p["PRIMARY_HOVER"]), ("disabled", "#9CA3AF")])

    style.configure("TCombobox",
                    fieldbackground=p["CARD"], background=p["CARD"],
                    bordercolor=p["BORDER"], lightcolor=p["BORDER"],
                    darkcolor=p["BORDER"], arrowcolor=p["TEXT"], padding=4)

    style.configure("Card.TFrame", background=p["CARD"])

apply_palette(PALETTE)

label_title = tk.Label(ventana, text="¡¡¡ELIGE TUS PREFERENCIAS!!!",
                       font=("Segoe UI Semibold", 26),
                       bg=PALETTE["BG"], fg=PALETTE["TEXT"])
label_title.pack(pady=(10, 6))

sub = tk.Label(ventana,
               text="Selecciona nivel, sección y músculo para ver la recomendación.",
               font=("Segoe UI", 9),
               bg=PALETTE["BG"], fg=PALETTE["SUBTEXT"])
sub.pack(pady=(0, 8))

left_panel = ttk.Frame(ventana, style="Card.TFrame")
left_panel.place(x=24, y=90, width=420, height=300)
left_border = tk.Frame(left_panel, bg=PALETTE["CARD"], highlightbackground=PALETTE["BORDER"], highlightthickness=1)
left_border.pack(fill="both", expand=True, padx=0, pady=0)

right_panel = ttk.Frame(ventana, style="Card.TFrame")
right_panel.place(x=470, y=90, width=380, height=300)
right_border = tk.Frame(right_panel, bg=PALETTE["CARD"], highlightbackground=PALETTE["BORDER"], highlightthickness=1)
right_border.pack(fill="both", expand=True, padx=0, pady=0)

label_uno = tk.Label(left_border, text="¿QUE NIVEL DESEAS?",
                     bg=PALETTE["CARD"], fg=PALETTE["SUBTEXT"])
label_uno.place(x=20, y=20)

radio = tk.StringVar(value="basico")
radio_basico = ttk.Radiobutton(left_border, text="BÁSICO", variable=radio, value="basico")
radio_basico.place(x=20, y=50)
radio_avanzado = ttk.Radiobutton(left_border, text="AVANZADO", variable=radio, value="avanzado")
radio_avanzado.place(x=140, y=50)

label_seccion = tk.Label(left_border, text="SECCION A TRABAJAR",
                         bg=PALETTE["CARD"], fg=PALETTE["SUBTEXT"])
label_seccion.place(x=20, y=95)

combo_seccion = ttk.Combobox(left_border, state="readonly",
                             values=["", "TREN SUPERIOR", "TREN INFERIOR"], width=28)
combo_seccion.place(x=180, y=95)

label_musculo = tk.Label(left_border, text="ELIGE MUSCULO",
                         bg=PALETTE["CARD"], fg=PALETTE["SUBTEXT"])
combo_musculo = ttk.Combobox(left_border, state="readonly", width=28)

opciones_dict = {
    "TREN SUPERIOR": ["PECHO", "ESPALDA"],
    "TREN INFERIOR": ["CUADRICEPS", "PANTORRILLA"]
}

def mostrar_combo_musculo(event):
    combo_musculo.set("")
    seleccion = combo_seccion.get()
    if seleccion in opciones_dict:
        label_musculo.place(x=20, y=145)
        combo_musculo["values"] = opciones_dict[seleccion]
        combo_musculo.place(x=180, y=145)

combo_seccion.bind("<<ComboboxSelected>>", mostrar_combo_musculo)

label_recomendaciones = tk.Label(right_border, text="RECOMENDACIONES",
                                 font=("Segoe UI", 16),
                                 bg=PALETTE["CARD"], fg=PALETTE["TEXT"])
label_recomendaciones.place(x=16, y=12)

card = tk.Frame(right_border, bg=PALETTE["CARD"],
                highlightbackground=PALETTE["BORDER"], highlightthickness=1)
card.place(x=16, y=52, width=340, height=210)

label_mensaje = tk.Message(
    card,
    text="Sin recomendacion...",
    font=("Segoe UI", 10),
    width=310,
    justify="left",
    bg=PALETTE["CARD"],
    fg=PALETTE["TEXT"]
)
label_mensaje.place(x=10, y=10)

# Botón acción
boton = ttk.Button(ventana, text="¡VAMOS!", width=20,
                   style="Primary.TButton", command=accion_sistema)
boton.place(x=360, y=420)

ventana.mainloop()

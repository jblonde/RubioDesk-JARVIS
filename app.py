import threading
import customtkinter as ctk
from ollama import chat as ollama_chat
import json
import os

# -----------------------------
# Configuración visual
# -----------------------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# -----------------------------
# Ventana principal
# -----------------------------
app = ctk.CTk()
app.title("RubioDesk Assistant")
app.geometry("800x550")

if os.path.exists("historial.json"):

    with open("historial.json", "r", encoding="utf-8") as f:
        historial = json.load(f)

else:

    historial = [
        {
            "role": "system",
            "content": (
                "Tu nombre es RubioDesk, casi J.A.R.V.I.S. "
                "Hablas español. "
                "Recuerda toda la conversación."
            )
        }
    ]

estado_pensando = False

# -----------------------------
# Función de envío
# -----------------------------
def mostrar_respuesta(texto):

    global estado_pensando

    estado_pensando = False

    app.title("🧠 RubioDesk J.A.R.V.I.S.")

    chatbox.insert(
        "end",
        f"\n🤖 J.A.R.V.I.S.: {texto}\n\n"
    )

    chatbox.see("end")


def animar_pensando():

    global animacion_id

    if not estado_pensando:
        return

    animacion_id += 1

    puntos = "." * ((animacion_id % 3) + 1)

    chatbox.delete("end-2l", "end-1l")

    chatbox.insert(
        "end",
        f"⚡ J.A.R.V.I.S. procesando solicitud{puntos}\n"
    )

    chatbox.see("end")

    app.after(500, animar_pensando)


def consultar_ia(mensaje):

    try:

        historial.append(
            {
                "role": "user",
                "content": mensaje
            }
        )

        respuesta = ollama_chat(
            model="llama3.2",
            messages=historial
        )

        texto = respuesta["message"]["content"]

        historial.append(
            {
                "role": "assistant",
                "content": texto
            }
        )
        
        if len(historial) > 20:
            historial[:] = [historial[0]] + historial[-19:]

    except Exception as e:

        texto = f"❌ Error: {e}"

    app.after(
        0,
        lambda: mostrar_respuesta(texto)
    )


def enviar():

    global estado_pensando

    mensaje = entrada.get().strip()

    if not mensaje:
        return

    chatbox.insert(
        "end",
        f"\n🧑 Tú: {mensaje}\n"
    )

    estado_pensando = True

    app.title(
        "🧠 RubioDesk J.A.R.V.I.S. - Analizando."
    )

    global animacion_id
    animacion_id = 0
    animar_pensando()

    entrada.delete(0, "end")

    threading.Thread(
        target=consultar_ia,
        args=(mensaje,),
        daemon=True
    ).start()
# -----------------------------
# Título
# -----------------------------
titulo = ctk.CTkLabel(
    app,
    text="🧠🤖 Hi i'm J.A.R.V.I.S. 🤖🧠",
    font=("Segoe UI", 26, "bold")
)
titulo.pack(pady=20)

# -----------------------------
# Panel superior
# -----------------------------
frame_info = ctk.CTkFrame(app)
frame_info.pack(fill="x", padx=20, pady=10)

prox_reunion = ctk.CTkLabel(
    frame_info,
    text="📅 Próxima reunión: Seguimiento CTTI - 14:00",
    font=("Segoe UI", 18)
)
prox_reunion.pack(pady=10)

correos = ctk.CTkLabel(
    frame_info,
    text="📧 Correos sin leer: 0",
    font=("Segoe UI", 18)
)
correos.pack(pady=10)

# -----------------------------
# Área de chat
# -----------------------------
chat_frame = ctk.CTkFrame(app)
chat_frame.pack(fill="both", expand=True, padx=20, pady=20)

chatbox = ctk.CTkTextbox(
    chat_frame,
    font=("Segoe UI", 14)
)
chatbox.pack(fill="both", expand=True, padx=10, pady=10)

# Mensaje inicial
chatbox.insert(
    "end",
    "🤖 IA: Hola Quim 👋\n"
    "Soy RubioDesk Assistant, casi J.A.R.V.I.S.\n"
    "Ya estoy conectado a Ollama y listo para ayudarte.\n\n"
    "Prueba preguntas como:\n"
    "• ¿Qué es Kubernetes?\n"
    "• Hazme una función Python\n"
    "• Explícame Docker\n\n"
)

# -----------------------------
# Entrada de texto
# -----------------------------
entrada = ctk.CTkEntry(
    chat_frame,
    placeholder_text="Pregúntame lo que quieras 🤖"
)
entrada.pack(fill="x", padx=20, pady=10)

# Enter para enviar
entrada.bind("<Return>", lambda event: enviar())

# -----------------------------
# Botón enviar
# -----------------------------
boton = ctk.CTkButton(
    chat_frame,
    text="Enviar",
    command=enviar
)
boton.pack(pady=10)

# Cursor activo al iniciar
entrada.focus()

# -----------------------------
# Iniciar aplicación
# -----------------------------
app.mainloop()
import threading
import customtkinter as ctk
from ollama import chat as ollama_chat
import json
import os
import subprocess
import webbrowser
import keyboard

# -----------------------------
# Configuración visual
# -----------------------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# -----------------------------
# Ventana principal
# -----------------------------
app = ctk.CTk()
launcher = ctk.CTkToplevel(app)
launcher.title("J.A.R.V.I.S.")
launcher.geometry("600x70")
launcher.withdraw()
launcher.attributes("-topmost", True)
launcher.resizable(False, False)

entrada_launcher = ctk.CTkEntry(
    launcher,
    placeholder_text="Escribe un comando..."
)

def centrar_launcher():

    ancho = 600
    alto = 70

    x = (launcher.winfo_screenwidth() // 2) - (ancho // 2)
    y = (launcher.winfo_screenheight() // 2) - (alto // 2)

    launcher.geometry(
        f"{ancho}x{alto}+{x}+{y}"
    )

    
entrada_launcher.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

def ejecutar_launcher(event=None):

    print("ENTER DETECTADO")

    comando = entrada_launcher.get().strip().lower()

    if comando == "abre calculadora":

        subprocess.Popen("calc.exe")

    elif comando == "abre bloc de notas":

        subprocess.Popen("notepad.exe")

    elif comando == "abre teams":

        try:
            os.startfile("ms-teams:")
        except:
            pass

    elif comando == "abre el correo":

        try: 

            webbrowser.open(
        "https://outlook.cloud.microsoft/mail/"
    )
        except:
            pass
    elif comando == "abre github":
    
            try: 
    
                webbrowser.open(
            "https://github.com/dashboard"
        )
            except:
                pass    

    elif comando == "abre slack":

        try:
            os.startfile("slack:")
        except:
            pass

    elif comando == "chat":

        mostrar_chat()

        ocultar_launcher()


entrada_launcher.bind(
    "<Return>",
    ejecutar_launcher
)

def mostrar_ventana():

    app.deiconify()
    app.attributes("-topmost", True)
    app.lift()
    app.focus_force()
    entrada.focus_set()
    app.after(
        500,
        lambda: app.attributes("-topmost", False)
    )
def mostrar_chat():

    app.deiconify()

    app.attributes("-topmost", True)

    app.lift()

    app.focus_force()

    entrada.focus_set()

    app.after(
        500,
        lambda: app.attributes("-topmost", False)
    )
def ocultar_chat():

    app.withdraw()
    
def mostrar_launcher():

    centrar_launcher()

    launcher.deiconify()

    launcher.lift()

    launcher.focus_force()

    entrada_launcher.delete(0, "end")

    entrada_launcher.focus_set()

def ocultar_launcher():

    launcher.withdraw()

def ocultar_ventana():

    app.withdraw()

    entrada_launcher.bind(
    "<Return>",
    ejecutar_launcher
)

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

    # Comando limpiar
    if mensaje.lower() == "/limpiar":

        chatbox.delete("1.0", "end")

        chatbox.insert(
            "end",
            "🤖 J.A.R.V.I.S.: Conversación limpiada.\n\n"
        )

        entrada.delete(0, "end")

        return

        # Comando ayuda
    if mensaje.lower() == "/ayuda":

        mostrar_respuesta(
            "Comandos disponibles:\n\n"
            "/ayuda\n"
            "/limpiar\n"
            "/oscuro\n"
            "/claro\n\n"
            "abre calculadora\n"
            "abre bloc de notas\n"
            "abre el correo\n"
            "abre slack\n"
            "abre teams\n"
            "abre github\n"
        )

        entrada.delete(0, "end")

        return

    # Tema oscuro
    if mensaje.lower() == "/oscuro":

        ctk.set_appearance_mode("dark")

        mostrar_respuesta(
            "Modo oscuro activado."
        )

        ocultar_ventana()

        entrada.delete(0, "end")

        return

    # Tema claro
    if mensaje.lower() == "/claro":

        ctk.set_appearance_mode("light")

        mostrar_respuesta(
            "Modo claro activado."
        )

        ocultar_ventana()

        entrada.delete(0, "end")

        return

        # Abrir calculadora
    if mensaje.lower() == "abre calculadora":

        subprocess.Popen("calc.exe")

        mostrar_respuesta(
            "Abriendo calculadora."
        )

        ocultar_ventana()

        entrada.delete(0, "end")

        return

    # Abrir bloc de notas
    if mensaje.lower() == "abre bloc de notas":

        subprocess.Popen("notepad.exe")

        mostrar_respuesta(
            "Abriendo Bloc de notas."
        )

        ocultar_ventana()

        entrada.delete(0, "end")

        return
    
        # Abrir slack
    if mensaje.lower() == "abre slack":

        subprocess.Popen("slack.exe")

        mostrar_respuesta(
            "Abriendo Slack."
        )

        ocultar_ventana()

        entrada.delete(0, "end")

        return

    # Abrir Outlook
    if mensaje.lower() == "abre el correo":

        try:

            webbrowser.open("https://outlook.cloud.microsoft/mail/")

            mostrar_respuesta(
                "Abriendo Outlook."
            )

            ocultar_ventana()

        except:

            mostrar_respuesta(
                "No he podido localizar Outlook."
            )

            ocultar_ventana()

        entrada.delete(0, "end")

        return
    
    #Abrir github
    if mensaje.lower() == "abre github":
    
            try:
    
                webbrowser.open("https://github.com/dashboard")
    
                mostrar_respuesta(
                    "Abriendo Github."
                )

                ocultar_ventana()
    
            except:
    
                mostrar_respuesta(
                    "No he podido localizar Github."
                )

                ocultar_ventana()
    
            entrada.delete(0, "end")
    
            return

    # Abrir Teams
    if mensaje.lower() == "abre teams":

        try:


            os.startfile("ms-teams:")


            mostrar_respuesta(
                "Abriendo Microsoft Teams."
            )

            ocultar_ventana()

        except:

            mostrar_respuesta(
                "No he podido localizar Microsoft Teams."
            )

        entrada.delete(0, "end")

        return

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
    "Usa el comando /ayuda para ver todas mis funcionalidades.\n\n"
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
app.withdraw()

keyboard.add_hotkey(
    "ctrl+alt+j",
    mostrar_chat
)

keyboard.add_hotkey(
    "ctrl+alt+b",
    mostrar_launcher
)

app.mainloop()
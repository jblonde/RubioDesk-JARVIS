# 🧠 RubioDesk J.A.R.V.I.S.

> Joaquim Artificial Responsive Virtual Intelligence System

RubioDesk J.A.R.V.I.S. es un asistente personal de escritorio desarrollado en Python que combina inteligencia artificial local, automatización de escritorio y herramientas de productividad accesibles mediante atajos globales.

El objetivo del proyecto es evolucionar desde un asistente conversacional local hasta una plataforma de productividad capaz de integrarse con Outlook, Teams, Microsoft 365, sistemas de tickets corporativos y automatizaciones del sistema.

---

# 🚀 Características actuales

## 🧠 Inteligencia Artificial Local

✅ Integración con Ollama

✅ Modelo Llama 3.2

✅ Conversación contextual

✅ Memoria conversacional

✅ Historial persistente

✅ Respuestas en español

✅ Funcionamiento 100% local

✅ Sin dependencias cloud para la IA

<img width="448" height="73" alt="image" src="https://github.com/user-attachments/assets/3e98f178-6359-426c-b47a-01624b60c7c5" />
<img width="791" height="406" alt="image" src="https://github.com/user-attachments/assets/b189963e-7409-4cff-bf12-5b610a6b5d78" />

---

## ⚡ Quick Launcher

Nuevo launcher rápido inspirado en PowerToys Run, Raycast y Alfred.

### Atajo global

```text
CTRL + ALT + B
```

Permite lanzar acciones rápidas desde cualquier aplicación.

### Ejemplos

```text
abre outlook
abre teams
abre slack
abre calculadora
abre bloc de notas
```

### Características

✅ Aparición instantánea

✅ Enfoque automático

✅ Ejecución sin ratón

✅ Ocultación automática

✅ Productividad rápida

---

## 💬 Chat Completo J.A.R.V.I.S.

Nueva interfaz independiente para conversaciones con IA.

### Atajo global

```text
CTRL + ALT + J
```

Funciones:

✅ Conversación contextual

✅ Memoria de conversación

✅ Historial persistente

✅ IA local mediante Ollama

✅ Modo chat independiente

---

## 🎛️ Comandos internos

Disponibles desde la interfaz principal:

```text
/ayuda

/limpiar

/claro

/oscuro
```

---

## 🚀 Apertura de aplicaciones

Actualmente soportado:

✅ Microsoft Outlook

✅ Microsoft Teams

✅ Slack

✅ Calculadora

✅ Bloc de notas

✅ Apertura de páginas web

---

# 🛠️ Tecnologías utilizadas

- Python
- CustomTkinter
- Ollama
- Llama 3.2
- Keyboard
- JSON
- Threading
- Webbrowser
- Subprocess

---

# 📸 Estado actual

Actualmente J.A.R.V.I.S. es capaz de:

- Mantener conversaciones mediante IA local.
- Recordar información durante la conversación.
- Almacenar historial persistente.
- Ejecutar aplicaciones del sistema.
- Lanzar servicios web.
- Trabajar con dos interfaces independientes.
- Ejecutarse mediante atajos globales del teclado.
- Funcionar sin depender de servicios externos de IA.

---

## Ejemplo de memoria

```text
Usuario:
Tengo una moto blanca.

J.A.R.V.I.S:
Entendido.

Usuario:
¿De qué color es mi moto?

J.A.R.V.I.S:
Tu moto es blanca.
```

---

## Ejemplo de launcher

```text
CTRL + ALT + B

> abre teams
```

↓

```text
Teams abierto
```

---

# ⚙️ Instalación

## Clonar repositorio

```bash
git clone https://github.com/jblonde/RubioDesk-JARVIS.git
```

## Entrar en la carpeta

```bash
cd RubioDesk-JARVIS
```

## Crear entorno virtual

```bash
python -m venv venv
```

## Activar entorno virtual

```bash
venv\Scripts\activate
```

## Instalar dependencias

```bash
pip install customtkinter
pip install ollama
pip install keyboard
```

## Instalar Ollama

https://ollama.com

## Descargar modelo

```bash
ollama pull llama3.2
```

## Ejecutar

```bash
python app.py
```

---

# 📌 Estado de versiones

| Versión | Estado | Descripción |
|----------|----------|----------|
| v1.0.0 | ✅ | IA Local |
| v1.1.0 | ✅ | Productividad y comandos |
| v1.2.0 | ✅ | Quick Launcher |
| v1.3.0 | 🚧 | Streaming de respuestas |
| v2.0.0 | 🚧 | Integración Microsoft 365 |

---

# 🗺️ Roadmap

## ✅ Versión 1.0 - IA Local

- [x] Interfaz gráfica
- [x] Integración Ollama
- [x] Memoria conversacional
- [x] Historial persistente
- [x] Conversación contextual

---

## ✅ Versión 1.1 - Productividad

- [x] Comandos internos
- [x] Sistema de ayuda
- [x] Limpiar conversación
- [x] Cambio de tema claro / oscuro
- [x] Apertura de aplicaciones
- [x] Apertura de servicios web

---

## ✅ Versión 1.2 - Quick Launcher

- [x] Launcher independiente
- [x] Hotkey global CTRL + ALT + B
- [x] Hotkey global CTRL + ALT + J
- [x] Separación Launcher / Chat
- [x] Gestión automática de enfoque
- [x] Productividad rápida

---

## 🚧 Versión 1.3 - Experiencia Conversacional

- [ ] Streaming de respuestas estilo ChatGPT
- [ ] Escritura progresiva
- [ ] Historial visual mejorado
- [ ] Ajustes avanzados

---

## 📅 Versión 2.0 - Microsoft 365

- [ ] Microsoft Graph
- [ ] Outlook Calendar
- [ ] Correos pendientes
- [ ] Agenda diaria
- [ ] Próxima reunión
- [ ] Resumen inteligente de la jornada

Ejemplos:

```text
¿Qué reuniones tengo hoy?

¿Cuál es mi próxima reunión?

¿Cuántos correos sin leer tengo?
```

---

## 💼 Versión 3.0 - Productividad Corporativa

- [ ] Teams Integration
- [ ] Jira
- [ ] Azure DevOps
- [ ] ServiceNow
- [ ] Dashboard de tickets

Ejemplos:

```text
¿Cuántos tickets tengo asignados?

¿Hay incidencias críticas?

¿Quién me ha escrito hoy en Teams?
```

---

## 🎙️ Versión 4.0 - Asistente por Voz

- [ ] Activación por voz
- [ ] "Hola J.A.R.V.I.S."
- [ ] Reconocimiento de voz
- [ ] Lectura de respuestas
- [ ] Conversación manos libres

---

## 🔔 Versión 5.0 - Asistente Personal Completo

- [ ] Inicio automático con Windows
- [ ] Notificaciones inteligentes
- [ ] Resumen diario automático
- [ ] Resumen de correos
- [ ] Resumen de reuniones
- [ ] Resumen de tickets

Ejemplo:

```text
Buenos días Joaquim.

Tienes:

- 3 reuniones hoy
- 5 correos sin leer
- 2 tickets asignados

Próxima reunión:
10:30 - Seguimiento de Proyecto
```

---

# 🎯 Objetivo final

Convertir RubioDesk J.A.R.V.I.S. en un asistente personal de productividad capaz de combinar:

✅ Inteligencia Artificial Local

✅ Microsoft 365


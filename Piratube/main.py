import tkinter as tk
from tkinter import messagebox
import yt_dlp
import threading
import os
import sys
from PIL import Image, ImageTk

# --- LÓGICA DE DETECCIÓN DE CARPETA DE MÚSICA ---

def obtener_ruta_musica():
    """Busca la carpeta de música oficial de Windows, si falla usa una local"""
    try:
        # Intenta obtener la ruta usando la variable de entorno USERPROFILE
        ruta_musica = os.path.join(os.environ['USERPROFILE'], 'Music')
        if os.path.exists(ruta_musica):
            return ruta_musica
    except Exception:
        pass
    
    # Si no existe o no estamos en Windows, crea una carpeta local
    if not os.path.exists("Music"):
        os.makedirs("Music")
    return "Music"

# --- LÓGICA SIMPLIFICADA ---

def actualizar_estado(mensaje, color="#333333"):
    """Cambia el texto central por uno amigable"""
    label_estado.config(text=mensaje, fg=color)

def restaurar_estado_despues(ms=3000):
    """Restaura el estado a 'Listo para descargar' después de X milisegundos"""
    root.after(ms, lambda: actualizar_estado("Listo para descargar", "#555555"))

def hilo_descarga():
    url = entrada_url.get().strip()
    if not url:
        messagebox.showwarning("Bryster", "Primero pega el link de la canción")
        return

    # Bloqueamos el botón y la entrada para evitar errores
    btn_descargar.config(state=tk.DISABLED, bg="#cccccc", text="ESPERE...")
    entrada_url.config(state=tk.DISABLED)
    actualizar_estado("⏳ Descargando tu música...", "#0056b3")
    
    # Obtenemos la ruta correcta (Music oficial o local)
    ruta_guardado = obtener_ruta_musica()

    opciones = {
        'format': 'bestaudio/best',
        # Guardamos en la ruta detectada
        'outtmpl': os.path.join(ruta_guardado, '%(title)s.%(ext)s'),
        'noplaylist': True,  # <--- SE DESACTIVAN LAS PLAYLISTS
        'ffmpeg_location': './ffmpeg.exe',
        'quiet': True,       # No ensucia la consola
        'no_warnings': True,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }

    try:
        with yt_dlp.YoutubeDL(opciones) as ydl:
            ydl.download([url])
        actualizar_estado("✅ ¡Finalizado con éxito!", "#28a745")
        restaurar_estado_despues(3000)  # Vuelve a "Listo para descargar" después de 3 segundos
    except Exception as e:
        actualizar_estado("❌ Error en el link", "#dc3545")
        restaurar_estado_despues(3000)  # También restaura después de mostrar error
        print(f"Error: {e}")
    finally:
        # Rehabilitamos la interfaz
        btn_descargar.config(state=tk.NORMAL, bg="#7769F3", text="▶ START")
        entrada_url.config(state=tk.NORMAL)
        entrada_url.delete(0, tk.END)
        on_focus_out(None) # Restaurar placeholder

def cerrar_app():
    root.destroy()
    os._exit(0)

# --- INTERFAZ FRIENDLY ---
root = tk.Tk()
root.title("Bryster")
root.protocol("WM_DELETE_WINDOW", cerrar_app)

try:
    img_fondo = Image.open("ipod_bg.png")
    bg_image = ImageTk.PhotoImage(img_fondo)
    root.geometry(f"{bg_image.width()}x{bg_image.height()}")
    root.resizable(False, False)
except:
    sys.exit()

canvas = tk.Canvas(root, width=bg_image.width(), height=bg_image.height(), highlightthickness=0)
canvas.pack()
canvas.create_image(0, 0, image=bg_image, anchor="nw")

# 0. TÍTULO ELEGANTE
titulo = tk.Label(root, text="Bryster", bg="#E3E3E2", fg="#7769F3",
                  font=("Arial", 16, "bold"), relief="flat")
canvas.create_window(200, 75, window=titulo, width=280, height=30)

# 0.5. INSTRUCCIÓN DEBAJO DEL TÍTULO
instruccion = tk.Label(root, text="Pega el link aquí", bg="#E3E3E2", fg="#7769F3",
                       font=("Arial", 8, "italic"), relief="flat")
canvas.create_window(200, 100, window=instruccion, width=280)

# 1. Barra de URL con diseño moderno
frame_url_outer = tk.Frame(root, bg="#7769F3", highlightthickness=0)
frame_url_inner = tk.Frame(frame_url_outer, bg="#FFFFFF", highlightthickness=0)
frame_url_inner.pack(fill="both", expand=True, padx=1, pady=1)

icon_label = tk.Label(frame_url_inner, text="🔎", bg="#FFFFFF", fg="#7769F3", font=("Arial", 12), padx=8)
icon_label.pack(side="left")

# Variable de control para el entrada
entrada_var = tk.StringVar(value="")

entrada_url = tk.Entry(frame_url_inner, bd=0, bg="#FFFFFF", fg="#333333",
                       font=("Arial", 10, "bold"), relief="flat", insertbackground="#7769F3",
                       textvariable=entrada_var)
entrada_url.pack(side="left", fill="both", expand=True, padx=5, pady=8)

def limpiar_entrada():
    entrada_var.set("")
    entrada_url.focus()

btn_clear = tk.Button(frame_url_inner, text="✕", bg="#FFFFFF", fg="#7769F3",
                      activebackground="#FFFFFF", activeforeground="#7769F3",
                      font=("Arial", 12, "bold"), border=0, cursor="hand2",
                      command=limpiar_entrada, relief="flat", padx=5)
btn_clear.pack(side="right", padx=5)

entrada_url.bind("<FocusIn>", lambda e: None)
entrada_url.bind("<FocusOut>", lambda e: None)

entrada_var.trace("w", lambda *args: None)

canvas.create_window(200, 130, window=frame_url_outer, width=270, height=40)

# 2. ESPACIO DE ESTADO
label_estado = tk.Label(root, text="Listo para descargar", bg="#E3E3E2",
                        font=("Arial", 10, "bold"), fg="#555555", wraplength=250)
canvas.create_window(200, 190, window=label_estado, width=280)

# 3. BOTÓN START
btn_descargar = tk.Button(root, text="▶ START", bg="#7769F3", fg="white",
                          activebackground="#5f52c7", relief="raised", bd=3,
                          font=("Arial", 11, "bold"), cursor="hand2",
                          command=lambda: threading.Thread(target=hilo_descarga).start())
canvas.create_window(200, 240, window=btn_descargar, width=140, height=38)

root.mainloop()
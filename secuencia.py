"""from pynput import keyboard
import pygame
import threading
import time

print("Reproduciendo música y grabando pulsos...")
print("Presioná SPACE para grabar el ritmo. Presioná ESC para terminar.")

# Lista para almacenar los tiempos de los beats
tiempos = []
tiempo_inicial = None
musica_iniciada = False  # <-- flag para no arrancar la música más de una vez

# Función para reproducir la música
def reproducir_musica():
    pygame.mixer.init()
    pygame.mixer.music.load("Tema Principal Rework.mp3")
      pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

# Capturar la pulsación de teclas
def on_press(key):
    global tiempo_inicial, musica_iniciada
    ahora = time.time()
    try:
        if key == keyboard.Key.space:
            if not musica_iniciada:
                # arranca la música en un hilo aparte
                threading.Thread(target=reproducir_musica, daemon=True).start()
                musica_iniciada = True

            if tiempo_inicial is None:
                tiempo_inicial = ahora
                tiempos.append(0.0)
                print(f"Tiempo acumulado: 0.000 s")
            else:
                tiempo_acumulado = ahora - tiempo_inicial
                tiempos.append(round(tiempo_acumulado, 3))
                print(f"Tiempo acumulado: {tiempos[-1]:.3f} s")
    except Exception as e:
        print(e)

# Guardar secuencia cuando se suelta ESC
def on_release(key):
    if key == keyboard.Key.esc:
        secuencia = [{"tiempo": t, "tecla": "space"} for t in tiempos]
        with open("secuencia.gd", "w") as f:
            f.write("extends Resource\n")
            f.write("class_name Secuencia\n\n")
            f.write("var data = [\n")
            for nota in secuencia:
                f.write(f'\t{{"tiempo": {nota["tiempo"]}, "tecla": "{nota["tecla"]}"}},\n')
            f.write("]\n")
        print("Secuencia guardada en secuencia.gd")
        return False

# Iniciar el listener de teclado
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
"""

from pynput import keyboard
import pygame
import threading
import time

print("Reproduciendo música y grabando pulsos...")
print("Presioná SPACE para grabar el ritmo. Presioná ESC para terminar.")

# === Preguntar al usuario qué secuencia quiere grabar ===
opciones = {
    "1": ("secuenciaAbajo.gd", "Abajo"),
    "2": ("secuenciaArriba.gd", "Arriba"),
    "3": ("secuenciaIzquierda.gd", "Izquierda"),
    "4": ("secuenciaDerecha.gd", "Derecha"),
}

print("\n¿Qué secuencia querés grabar?")
print("1) Abajo\n2) Arriba\n3) Izquierda\n4) Derecha")
eleccion = input("Elegí una opción (1-4): ").strip()

if eleccion not in opciones:
    print("Opción inválida. Cerrando programa.")
    exit()

archivo_salida, nombre_clase = opciones[eleccion]
print(f"Grabando secuencia: {archivo_salida} ({nombre_clase})")

# === Variables globales ===
tiempos = []
tiempo_inicial = None
musica_iniciada = False  # flag para no arrancar la música más de una vez

# === Función para reproducir la música ===
def reproducir_musica():
    pygame.mixer.init()
    pygame.mixer.music.load("Tema Principal Rework.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

# === Capturar la pulsación de teclas ===
def on_press(key):
    global tiempo_inicial, musica_iniciada
    ahora = time.time()
    try:
        if key == keyboard.Key.space:
            if not musica_iniciada:
                # arranca la música en un hilo aparte
                threading.Thread(target=reproducir_musica, daemon=True).start()
                musica_iniciada = True

            if tiempo_inicial is None:
                tiempo_inicial = ahora
                tiempos.append(0.0)
                print(f"Tiempo acumulado: 0.000 s")
            else:
                tiempo_acumulado = ahora - tiempo_inicial
                tiempos.append(round(tiempo_acumulado, 3))
                print(f"Tiempo acumulado: {tiempos[-1]:.3f} s")
    except Exception as e:
        print(e)

# === Guardar secuencia cuando se suelta ESC ===
def on_release(key):
    if key == keyboard.Key.esc:
        with open(archivo_salida, "w") as f:
            f.write("extends Resource\n")
            f.write(f"class_name Secuencia{nombre_clase}\n\n")
            f.write("var data = [\n\n")
            for nota in tiempos:
                f.write(f'\t{{"tiempo": {nota}, "tecla": "space"}},\n\n')
            f.write("]\n")
        print(f"Secuencia guardada en {archivo_salida}")
        return False

# === Iniciar el listener de teclado ===
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()

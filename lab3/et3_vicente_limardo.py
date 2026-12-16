import sys
import requests
from utilidades import cargar_variable

TITULO_SALA = "et3_vicente_limardo"
NOMBRE_COMPLETO = "Vicente Limardo"
CORREOS = [
    "ed.arriagada@duocuc.cl",
    "ale.sotou@duocuc.cl",
    "vi.limardo@duocuc.cl",
]

API = "https://webexapis.com/v1"
TOKEN = cargar_variable("WEBEX_TOKEN")
ENCABEZADOS = {
    "Authorization": "Bearer " + TOKEN,
    "Content-Type": "application/json",
}

print("=== Ítem 3: crear la sala ===")
respuesta = requests.post(API + "/rooms", headers=ENCABEZADOS,
                          json={"title": TITULO_SALA}, timeout=20)

if respuesta.status_code == 200:
    sala = respuesta.json()
    print("Sala creada correctamente")
    print("Título de la sala:", sala["title"])
    print("ID de la sala:", sala["id"])
else:
    print("No se pudo crear la sala. Código de error:", respuesta.status_code)
    sys.exit(1)

id_sala = sala["id"]

print("\n=== Ítem 4: agregar usuarios a la sala ===")
for correo in CORREOS:
    cuerpo = {"roomId": id_sala, "personEmail": correo}
    r = requests.post(API + "/memberships", headers=ENCABEZADOS,
                      json=cuerpo, timeout=20)
    if r.status_code == 200:
        print("Agregado:", correo)
    else:
        print("No se pudo agregar", correo, "- código de error:", r.status_code)

print("\n=== Ítem 4: miembros de la sala ===")
r = requests.get(API + "/memberships", headers=ENCABEZADOS,
                 params={"roomId": id_sala}, timeout=20)
if r.status_code == 200:
    miembros = r.json()["items"]
    print("Total de miembros:", len(miembros))
    for miembro in miembros:
        nombre = miembro.get("personDisplayName", "(sin nombre)")
        print("-", nombre, "<" + miembro["personEmail"] + ">")
else:
    print("No se pudieron listar los miembros. Código de error:", r.status_code)

print("\n=== Ítem 4: enviar mensaje a la sala ===")
texto = "Saludos Webex, mi nombre es " + NOMBRE_COMPLETO
r = requests.post(API + "/messages", headers=ENCABEZADOS,
                  json={"roomId": id_sala, "text": texto}, timeout=20)
if r.status_code == 200:
    print("Mensaje enviado:", texto)
else:
    print("No se pudo enviar el mensaje. Código de error:", r.status_code)
import json
import firebase_admin
from firebase_admin import credentials, firestore

# Inicializar Firebase con tu cuenta de servicio
cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred)

db = firestore.client()

# Cargar JSON con enfermedades
with open("enfermedades.json", "r", encoding="utf-8") as f:
    enfermedades = json.load(f)

# Subir cada enfermedad a Firestore
for enfermedad in enfermedades:
    nombre = enfermedad["nombre"]
    sintomas = enfermedad["sintomas"]

    db.collection("enfermedades").document(nombre).set({
        "nombre": nombre,
        "sintomas": sintomas
    })

print("✅ Todas las enfermedades se han subido correctamente.")

import json
import os

RUTA = os.path.join("data", "save.json")


def guardar(criatura):
    """Guarda el estado de la criatura en data/save.json."""
    os.makedirs("data", exist_ok=True)
    with open(RUTA, "w", encoding="utf-8") as f:
        json.dump(criatura.estado(), f, indent=2, ensure_ascii=False)


def cargar():
    """Lee data/save.json. Devuelve None si no existe partida guardada."""
    if not os.path.exists(RUTA):
        return None
    with open(RUTA, "r", encoding="utf-8") as f:
        return json.load(f)
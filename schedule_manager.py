import json
import os
from windows_scheduler import aggiorna_task, crea_task, elimina_task

FILE = "schedules.json"


# ==========================================================
# CARICAMENTO / SALVATAGGIO
# ==========================================================
def load_schedules():
    if not os.path.exists(FILE):
        return {"schedules": []}

    try:
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        # file corrotto → reset
        return {"schedules": []}


def save_schedules(data):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def get_schedules():
    return load_schedules()["schedules"]


# ==========================================================
# CREATE
# ==========================================================
def create_schedule(name, days, time):
    data = load_schedules()

    # controllo duplicato nel JSON
    for sch in data["schedules"]:
        if sch["id"].lower() == name.lower():
            return False, "Esiste già uno schedule con questo nome."

    # CREA TASK SU WINDOWS
    ok, msg = crea_task(name, days, time)
    if not ok:
        return False, "Errore nella creazione del task Windows:\n" + msg

    # Salva nel JSON
    data["schedules"].append({
        "id": name,
        "days": days,
        "time": time
    })
    save_schedules(data)

    return True, "Schedule creato."


# ==========================================================
# DELETE
# ==========================================================
def delete_schedule(schedule_id):
    data = load_schedules()

    # ↓ elimino dal JSON
    before = len(data["schedules"])
    data["schedules"] = [sch for sch in data["schedules"] if sch["id"] != schedule_id]
    after = len(data["schedules"])

    if after == before:
        return False, "Schedule non trovato."

    save_schedules(data)

    # ↓ elimino dal Task Scheduler
    elimina_task(schedule_id)

    return True, "Schedule eliminato."


# ==========================================================
# UPDATE
# ==========================================================
def update_schedule(old_id, new_id, days, time):
    data = load_schedules()

    # Se si cambia nome → controllare se il nuovo nome esiste già
    if old_id.lower() != new_id.lower():
        for sch in data["schedules"]:
            if sch["id"].lower() == new_id.lower():
                return False, "Esiste già uno schedule con questo nome."

    found = False
    for sch in data["schedules"]:
        if sch["id"] == old_id:
            sch["id"] = new_id
            sch["days"] = days
            sch["time"] = time
            found = True
            break

    if not found:
        return False, "Schedule non trovato."

    save_schedules(data)

    # Aggiorna Windows Task Scheduler
    ok, msg = aggiorna_task(old_id, new_id, days, time)

    if not ok:
        return False, "Errore aggiornamento Task Scheduler:\n" + msg

    return True, "Schedule aggiornato."

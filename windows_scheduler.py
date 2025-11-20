import subprocess

MAPPA_GIORNI = {
    "Lunedì": "Monday",
    "Martedì": "Tuesday",
    "Mercoledì": "Wednesday",
    "Giovedì": "Thursday",
    "Venerdì": "Friday",
    "Sabato": "Saturday",
    "Domenica": "Sunday"
}


def crea_task(schedule_id, giorni, orario):
    """Crea un task Windows con nome = schedule_id"""

    # converte i giorni italiani in inglesi
    giorni_eng = [MAPPA_GIORNI[g] for g in giorni]

    giorni_str = ",".join(giorni_eng)

    cmd = f"""
$action = New-ScheduledTaskAction -Execute "shutdown.exe" -Argument "-s -t 0";
$trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek {giorni_str} -At {orario};
Register-ScheduledTask -TaskName "{schedule_id}" -Action $action -Trigger $trigger -RunLevel Highest -Force;
"""

    subprocess.run(["powershell", "-Command", cmd], shell=True)


def elimina_task(schedule_id):
    """Elimina un task Windows"""
    cmd = f"Unregister-ScheduledTask -TaskName '{schedule_id}' -Confirm:$false"
    subprocess.run(["powershell", "-Command", cmd], shell=True)


def aggiorna_task(old_id, new_id, giorni, orario):
    """Aggiorna task (in realtà lo ricrea)"""

    elimina_task(old_id)
    crea_task(new_id, giorni, orario)

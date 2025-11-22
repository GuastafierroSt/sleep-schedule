import subprocess

# Cartella nel Task Scheduler (Opzione A)
TASK_FOLDER = "\\ShutdownSchedule\\"

MAPPA_GIORNI = {
    "Lunedì": "Monday",
    "Martedì": "Tuesday",
    "Mercoledì": "Wednesday",
    "Giovedì": "Thursday",
    "Venerdì": "Friday",
    "Sabato": "Saturday",
    "Domenica": "Sunday",
}


def _run_powershell(cmd: str):
    """
    Esegue un comando PowerShell e ritorna:
    (ok: bool, output+error: str)
    """
    result = subprocess.run(
        [
            "powershell",
            "-NoProfile",
            "-ExecutionPolicy",
            "Bypass",
            "-Command",
            cmd,
        ],
        capture_output=True,
        text=True,
    )
    ok = result.returncode == 0
    output = (result.stdout or "") + (result.stderr or "")
    return ok, output


def crea_task(schedule_id: str, giorni: list[str], orario: str):
    """
    Crea un task Windows con nome = schedule_id
    nella cartella \\ShutdownSchedule\\

    Ritorna (ok: bool, msg: str)
    """

    # converte i giorni italiani in inglese completi (Monday, Tuesday, ...)
    giorni_eng = [MAPPA_GIORNI[g] for g in giorni]
    # esempio: "Monday,Wednesday,Friday"
    giorni_str = ",".join(giorni_eng)

    # IMPORTANTE: orario tra virgolette
    cmd = f"""
$action = New-ScheduledTaskAction -Execute "shutdown.exe" -Argument "-s -t 0";
$trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek {giorni_str} -At "{orario}";
$principal = New-ScheduledTaskPrincipal -UserId "$env:USERNAME" -LogonType S4U -RunLevel Highest;

Register-ScheduledTask `
    -TaskName "{schedule_id}" `
    -TaskPath "{TASK_FOLDER}" `
    -Action $action `
    -Trigger $trigger `
    -Principal $principal `
    -Settings (New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew) `
    -Force;
"""

    return _run_powershell(cmd)


def elimina_task(schedule_id: str):
    """
    Elimina un task Windows con nome = schedule_id
    dalla cartella \\ShutdownSchedule\\
    """
    cmd = f"""
Unregister-ScheduledTask -TaskName "{schedule_id}" -TaskPath "{TASK_FOLDER}" -Confirm:$false;
"""
    return _run_powershell(cmd)


def aggiorna_task(old_id: str, new_id: str, giorni: list[str], orario: str):
    """
    Aggiorna un task esistente:
    in pratica elimina il vecchio e crea il nuovo.
    """
    # elimino il vecchio (se fallisce, continuo comunque a creare il nuovo)
    _run_powershell(
        f'Unregister-ScheduledTask -TaskName "{old_id}" -TaskPath "{TASK_FOLDER}" -Confirm:$false;'
    )

    # creo il nuovo
    return crea_task(new_id, giorni, orario)

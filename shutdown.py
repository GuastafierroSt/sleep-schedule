import customtkinter as ctk
from CTkMessagebox import CTkMessagebox
from CTkCollapsibleMultiSelect import CTkCollapsibleMultiSelect
from schedule_manager import create_schedule, get_schedules
import subprocess
import re


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# =========================================================
# VALIDAZIONE NOME SCHEDULE
# =========================================================
def nome_valido(nome: str):
    """Consente solo caratteri sicuri per Task Scheduler."""
    return bool(re.match(r"^[A-Za-z0-9_-]+$", nome))


# =========================================================
# UNA TANTUM
# =========================================================
def conferma_spegnimento():
    minuti = entry_minuti.get()

    if not minuti.isdigit():
        error_label.configure(text="Inserisci un numero valido.")
        return

    minuti = int(minuti)

    if minuti < 1 or minuti > 180:
        error_label.configure(text="Valore fuori range (1–180).")
        return

    error_label.configure(text="")

    risposta = CTkMessagebox(
        title="Conferma spegnimento",
        message=f"Hai selezionato {minuti} minuti.\nProcedere?",
        icon="question",
        option_1="Annulla",
        option_2="OK"
    ).get()

    if risposta == "OK":
        secondi = minuti * 60
        CTkMessagebox(
            title="Spegnimento programmato",
            message=f"Il PC si spegnerà tra {minuti} minuti.",
            icon="check"
        )
        subprocess.run(["shutdown", "-s", "-t", str(secondi)], shell=True)


# =========================================================
# CREAZIONE SCHEDULE
# =========================================================
def crea_schedule():
    nome = schedule_name_entry.get().strip()
    giorni = days_multiselect.get_selections()
    ora = hour_selector.get()
    minuti = minute_selector.get()

    if not nome:
        CTkMessagebox(title="Errore", message="Inserisci un nome per lo schedule.", icon="cancel")
        return

    if not nome_valido(nome):
        CTkMessagebox(
            title="Errore",
            message="Il nome può contenere solo lettere, numeri, '_' e '-'",
            icon="cancel"
        )
        return

    # controllo duplicati
    for sch in get_schedules():
        if sch["id"].lower() == nome.lower():
            CTkMessagebox(title="Errore", message="Esiste già uno schedule con questo nome.", icon="cancel")
            return

    if not giorni:
        CTkMessagebox(title="Errore", message="Seleziona almeno un giorno.", icon="cancel")
        return

    orario = f"{ora}:{minuti}"

    risposta = CTkMessagebox(
        title="Conferma Schedule",
        message=f"Nome: {nome}\nGiorni: {', '.join(giorni)}\nOrario: {orario}",
        icon="question",
        option_1="Annulla",
        option_2="Crea"
    ).get()

    if risposta == "Crea":
        ok, msg = create_schedule(nome, giorni, orario)

        CTkMessagebox(title="OK", message="Schedule creato!", icon="check")


# =========================================================
# TOGGLE MODALITÀ
# =========================================================
def switch_mode():
    if mode_switch.get() == "spegnimento":
        frame_una_tantum.pack(fill="x", pady=10)
        frame_schedule.pack_forget()
    else:
        frame_una_tantum.pack_forget()
        frame_schedule.pack(fill="x", pady=10)


# =========================================================
# UI PRINCIPALE
# =========================================================
def main():
    global entry_minuti, error_label
    global days_multiselect, hour_selector, minute_selector
    global frame_una_tantum, frame_schedule
    global mode_switch, schedule_name_entry

    app = ctk.CTk()
    app.title("Auto Shutdown")
    app.geometry("420x650")

    # -----------------------------------------------
    # SWITCH MODALITÀ
    # -----------------------------------------------
    switch_frame = ctk.CTkFrame(app)
    switch_frame.pack(pady=10)

    mode_switch = ctk.CTkSegmentedButton(
        switch_frame,
        values=["spegnimento", "spegnimento programmato"],
        command=lambda _: switch_mode()
    )
    mode_switch.set("spegnimento")
    mode_switch.pack()

    # -----------------------------------------------
    # FRAME: UNA TANTUM
    # -----------------------------------------------
    frame_una_tantum = ctk.CTkFrame(app)

    label = ctk.CTkLabel(frame_una_tantum, text="Spegnimento immediato", font=("Arial", 18))
    label.pack(pady=10)

    sublabel = ctk.CTkLabel(frame_una_tantum, text="Tra quanti minuti spegnere il PC?")
    sublabel.pack()

    entry_minuti = ctk.CTkEntry(frame_una_tantum, width=100)
    entry_minuti.insert(0, "1")
    entry_minuti.pack(pady=5)

    error_label = ctk.CTkLabel(frame_una_tantum, text="", text_color="red")
    error_label.pack()

    btn = ctk.CTkButton(frame_una_tantum, text="Conferma", width=150, command=conferma_spegnimento)
    btn.pack(pady=15)

    # -----------------------------------------------
    # FRAME: SCHEDULE
    # -----------------------------------------------
    frame_schedule = ctk.CTkFrame(app)

    # NOME SCHEDULE
    name_label = ctk.CTkLabel(frame_schedule, text="Nome schedule:")
    name_label.pack(pady=(10, 0))

    schedule_name_entry = ctk.CTkEntry(frame_schedule, width=250)
    schedule_name_entry.pack(pady=5)

    # MultiSelect apribile
    days_multiselect = CTkCollapsibleMultiSelect(
        frame_schedule,
        title="Giorni",
        options=["Lunedì", "Martedì", "Mercoledì", "Giovedì", "Venerdì", "Sabato", "Domenica"]
    )
    days_multiselect.pack(fill="x", padx=10, pady=10)

    # ORA + MINUTI sulla stessa riga
    time_row = ctk.CTkFrame(frame_schedule)
    time_row.pack(pady=10)

    hour_selector = ctk.CTkOptionMenu(
        time_row,
        values=[f"{h:02d}" for h in range(24)],
        width=90
    )
    hour_selector.grid(row=0, column=0, padx=5)

    minute_selector = ctk.CTkOptionMenu(
        time_row,
        values=[f"{m:02d}" for m in range(0, 60, 5)],
        width=90
    )
    minute_selector.grid(row=0, column=1, padx=5)

    # Bottone Crea Schedule
    create_btn = ctk.CTkButton(
        frame_schedule,
        text="Crea Schedule",
        command=crea_schedule,
        width=180
    )
    create_btn.pack(pady=20)

    switch_mode()
    app.mainloop()


if __name__ == "__main__":
    main()

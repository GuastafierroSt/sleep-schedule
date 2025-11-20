import customtkinter as ctk
from CTkMessagebox import CTkMessagebox
from CTkCollapsibleMultiSelect import CTkCollapsibleMultiSelect
from schedule_manager import create_schedule, get_schedules, delete_schedule, update_schedule
import subprocess
import re
from windows_scheduler import crea_task, elimina_task, aggiorna_task

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

editing_schedule_id = None  # None = modalità crea, non modifica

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
# CARICA UNO SCHEDULE NEL FORM (MODIFICA)
# =========================================================
def carica_schedule_in_form(schedule_id, parent_window=None):
    global editing_schedule_id

    schedules = get_schedules()
    sch_trovato = None
    for sch in schedules:
        if sch["id"] == schedule_id:
            sch_trovato = sch
            break

    if sch_trovato is None:
        CTkMessagebox(title="Errore", message="Schedule non trovato.", icon="cancel")
        return

    # porta la UI in modalità "spegnimento programmato"
    mode_switch.set("spegnimento programmato")
    switch_mode()

    # compila i campi
    schedule_name_entry.delete(0, "end")
    schedule_name_entry.insert(0, sch_trovato["id"])

    # giorni
    for opt, var in days_multiselect.vars.items():
        var.set(opt in sch_trovato["days"])
    # aggiorna label "Selezionati: ..."
    if hasattr(days_multiselect, "update_selected_label"):
        days_multiselect.update_selected_label()

    # orario
    try:
        hh, mm = sch_trovato["time"].split(":")
        hour_selector.set(hh)
        minute_selector.set(mm)
    except Exception:
        pass

    # setta modalità "modifica"
    editing_schedule_id = schedule_id
    create_btn.configure(text="Salva modifiche")

    if parent_window is not None:
        parent_window.destroy()


# =========================================================
# CREAZIONE / UPDATE SCHEDULE
# =========================================================
def crea_schedule():
    global editing_schedule_id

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

    if not giorni:
        CTkMessagebox(title="Errore", message="Seleziona almeno un giorno.", icon="cancel")
        return

    orario = f"{ora}:{minuti}"

    if editing_schedule_id is None:
        # --------- CREAZIONE ---------
        # ulteriore controllo duplicati lato UI
        for sch in get_schedules():
            if sch["id"].lower() == nome.lower():
                CTkMessagebox(title="Errore", message="Esiste già uno schedule con questo nome.", icon="cancel")
                return

        risposta = CTkMessagebox(
            title="Conferma Schedule",
            message=f"Nome: {nome}\nGiorni: {', '.join(giorni)}\nOrario: {orario}",
            icon="question",
            option_1="Annulla",
            option_2="Crea"
        ).get()

        if risposta != "Crea":
            return

        ok, msg = create_schedule(nome, giorni, orario)
        crea_task(nome, giorni, orario)
        if not ok:
            CTkMessagebox(title="Errore", message=msg, icon="cancel")
            return

        CTkMessagebox(title="OK", message="Schedule creato!", icon="check")

    else:
        # --------- UPDATE ---------
        risposta = CTkMessagebox(
            title="Modifica Schedule",
            message=f"Aggiornare lo schedule '{editing_schedule_id}'?\n\nNuovo nome: {nome}\nGiorni: {', '.join(giorni)}\nOrario: {orario}",
            icon="question",
            option_1="Annulla",
            option_2="Salva"
        ).get()

        if risposta != "Salva":
            return

        ok, msg = update_schedule(editing_schedule_id, nome, giorni, orario)
        aggiorna_task(editing_schedule_id, nome, giorni, orario)
        if not ok:
            CTkMessagebox(title="Errore", message=msg, icon="cancel")
            return

        CTkMessagebox(title="OK", message="Schedule aggiornato!", icon="check")
        editing_schedule_id = None
        create_btn.configure(text="Crea Schedule")

    # potremmo qui fare un refresh della vista gestione se fosse aperta


# =========================================================
# FINESTRA "GESTISCI SCHEDULE"
# =========================================================
def apri_gestione_schedule():
    win = ctk.CTkToplevel()
    win.title("Gestisci schedule")
    win.geometry("420x500")
    win.grab_set()

    container = ctk.CTkFrame(win)
    container.pack(fill="both", expand=True, padx=10, pady=10)

    def refresh_cards():
        for widget in container.winfo_children():
            widget.destroy()

        schedules = get_schedules()
        if not schedules:
            empty = ctk.CTkLabel(container, text="Nessuno schedule creato.", text_color="#aaaaaa")
            empty.pack(pady=10)
            return

        for sch in schedules:
            card = ctk.CTkFrame(container, fg_color="#222222", corner_radius=8)
            card.pack(fill="x", pady=6)

            title = ctk.CTkLabel(card, text=sch["id"], font=("Arial", 14, "bold"), anchor="w")
            title.pack(fill="x", padx=10, pady=(8, 0))

            days_text = ", ".join(sch["days"])
            info_days = ctk.CTkLabel(card, text=f"Giorni: {days_text}", anchor="w")
            info_days.pack(fill="x", padx=10)

            info_time = ctk.CTkLabel(card, text=f"Orario: {sch['time']}", anchor="w")
            info_time.pack(fill="x", padx=10, pady=(0, 8))

            btn_row = ctk.CTkFrame(card, fg_color="transparent")
            btn_row.pack(fill="x", padx=10, pady=(0, 8))

            def on_modifica(sid=sch["id"]):
                carica_schedule_in_form(sid, parent_window=win)

            def on_elimina(sid=sch["id"]):
                risposta = CTkMessagebox(
                    title="Conferma eliminazione",
                    message=f"Vuoi eliminare lo schedule '{sid}'?",
                    icon="warning",
                    option_1="Annulla",
                    option_2="Elimina"
                ).get()
                if risposta == "Elimina":
                    ok, msg = delete_schedule(sid)
                    elimina_task(sid)
                    if ok:
                        CTkMessagebox(title="OK", message=msg, icon="check")
                        refresh_cards()
                    else:
                        CTkMessagebox(title="Errore", message=msg, icon="cancel")

            mod_btn = ctk.CTkButton(btn_row, text="Modifica", width=80, command=on_modifica)
            mod_btn.pack(side="left", padx=5)

            del_btn = ctk.CTkButton(
                btn_row,
                text="Elimina",
                width=80,
                fg_color="#990000",
                hover_color="#bb0000",
                command=on_elimina
            )
            del_btn.pack(side="left", padx=5)

    refresh_cards()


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
    global mode_switch, schedule_name_entry, create_btn

    app = ctk.CTk()
    app.title("Auto Shutdown")
    app.geometry("420x700")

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

    # Bottone Crea / Salva Schedule
    create_btn = ctk.CTkButton(
        frame_schedule,
        text="Crea Schedule",
        command=crea_schedule,
        width=180
    )
    create_btn.pack(pady=10)

    # Bottone Gestisci Schedule
    manage_btn = ctk.CTkButton(
        frame_schedule,
        text="Gestisci schedule",
        command=apri_gestione_schedule,
        width=180
    )
    manage_btn.pack(pady=(0, 20))

    switch_mode()
    app.mainloop()


if __name__ == "__main__":
    main()

import customtkinter as ctk
from CTkMessagebox import CTkMessagebox
from CTkCollapsibleMultiSelect import CTkCollapsibleMultiSelect
from schedule_manager import create_schedule, get_schedules, delete_schedule, update_schedule
import subprocess
import re

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

editing_schedule_id = None  # None → modalità crea


# =========================================================
# VALIDAZIONE NOME
# =========================================================
def nome_valido(nome: str):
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
# CARICA FORM IN MODIFICA
# =========================================================
def carica_schedule_in_form(schedule_id, parent_window=None):
    global editing_schedule_id

    schedules = get_schedules()
    sch = next((s for s in schedules if s["id"] == schedule_id), None)

    if sch is None:
        CTkMessagebox(title="Errore", message="Schedule non trovato.", icon="cancel")
        return

    mode_switch.set("spegnimento programmato")
    switch_mode()

    # nome
    schedule_name_entry.delete(0, "end")
    schedule_name_entry.insert(0, sch["id"])

    # giorni
    for opt, var in days_multiselect.vars.items():
        var.set(opt in sch["days"])
    if hasattr(days_multiselect, "update_selected_label"):
        days_multiselect.update_selected_label()

    # orario
    hh, mm = sch["time"].split(":")
    hour_selector.set(hh)
    minute_selector.set(mm)

    editing_schedule_id = schedule_id
    create_btn.configure(text="Salva modifiche")

    if parent_window:
        parent_window.destroy()


# =========================================================
# CREA / UPDATE SCHEDULE
# =========================================================
def crea_schedule():
    global editing_schedule_id

    nome = schedule_name_entry.get().strip()
    giorni = days_multiselect.get_selections()
    ora = hour_selector.get()
    minuti = minute_selector.get()
    orario = f"{ora}:{minuti}"

    # Validazioni
    if not nome:
        CTkMessagebox(title="Errore", message="Inserisci un nome.", icon="cancel")
        return

    if not nome_valido(nome):
        CTkMessagebox(
            title="Errore",
            message="Il nome può contenere solo lettere, numeri, _ e -",
            icon="cancel"
        )
        return

    if not giorni:
        CTkMessagebox(title="Errore", message="Seleziona almeno un giorno.", icon="cancel")
        return

    # ---- CREAZIONE ----
    if editing_schedule_id is None:

        risposta = CTkMessagebox(
            title="Conferma",
            message=f"Nome: {nome}\nGiorni: {', '.join(giorni)}\nOrario: {orario}",
            icon="question",
            option_1="Annulla",
            option_2="Crea"
        ).get()

        if risposta != "Crea":
            return

        ok, msg = create_schedule(nome, giorni, orario)
        if not ok:
            CTkMessagebox(title="Errore", message=msg, icon="cancel")
            return

        CTkMessagebox(title="OK", message="Schedule creato!", icon="check")

    # ---- UPDATE ----
    else:

        risposta = CTkMessagebox(
            title="Modifica schedule",
            message=f"Aggiornare '{editing_schedule_id}'?\nNuovo nome: {nome}",
            icon="question",
            option_1="Annulla",
            option_2="Salva"
        ).get()

        if risposta != "Salva":
            return

        ok, msg = update_schedule(editing_schedule_id, nome, giorni, orario)
        if not ok:
            CTkMessagebox(title="Errore", message=msg, icon="cancel")
            return

        CTkMessagebox(title="OK", message="Schedule modificato!", icon="check")

        editing_schedule_id = None
        create_btn.configure(text="Crea Schedule")


# =========================================================
# GESTIONE SCHEDULE
# =========================================================
def apri_gestione_schedule():
    win = ctk.CTkToplevel()
    win.title("Gestisci schedule")
    win.geometry("420x500")
    win.grab_set()

    container = ctk.CTkFrame(win)
    container.pack(fill="both", expand=True, padx=10, pady=10)

    def refresh_cards():
        for w in container.winfo_children():
            w.destroy()

        schedules = get_schedules()
        if not schedules:
            ctk.CTkLabel(container, text="Nessuno schedule creato.", text_color="#aaa").pack()
            return

        for sch in schedules:
            card = ctk.CTkFrame(container, fg_color="#222222")
            card.pack(fill="x", pady=6)

            ctk.CTkLabel(card, text=sch["id"], font=("Arial", 14, "bold")).pack(anchor="w", padx=10, pady=(8, 0))
            ctk.CTkLabel(card, text=f"Giorni: {', '.join(sch['days'])}").pack(anchor="w", padx=10)
            ctk.CTkLabel(card, text=f"Orario: {sch['time']}").pack(anchor="w", padx=10, pady=(0, 8))

            row = ctk.CTkFrame(card)
            row.pack(pady=5)

            ctk.CTkButton(row, text="Modifica", width=80,
                          command=lambda sid=sch["id"]: carica_schedule_in_form(sid, win)).pack(side="left", padx=5)

            ctk.CTkButton(row, text="Elimina", width=80,
                          fg_color="#990000", hover_color="#bb0000",
                          command=lambda sid=sch["id"]: elimina_sched(sid, refresh_cards)).pack(side="left", padx=5)

    def elimina_sched(sid, refresh):
        resp = CTkMessagebox(
            title="Conferma",
            message=f"Eliminare '{sid}'?",
            icon="warning",
            option_1="Annulla",
            option_2="Elimina"
        ).get()

        if resp == "Elimina":
            ok, msg = delete_schedule(sid)
            if ok:
                CTkMessagebox(title="OK", message=msg, icon="check")
                refresh()
            else:
                CTkMessagebox(title="Errore", message=msg, icon="cancel")

    refresh_cards()


# =========================================================
# SWITCH
# =========================================================
def switch_mode():
    if mode_switch.get() == "spegnimento":
        frame_una_tantum.pack(fill="x", pady=10)
        frame_schedule.pack_forget()
    else:
        frame_una_tantum.pack_forget()
        frame_schedule.pack(fill="x", pady=10)


# =========================================================
# UI MAIN
# =========================================================
def main():
    global entry_minuti, error_label
    global days_multiselect, hour_selector, minute_selector
    global frame_una_tantum, frame_schedule
    global mode_switch, schedule_name_entry, create_btn

    app = ctk.CTk()
    app.title("Auto Shutdown")
    app.geometry("420x700")

    # SWITCH
    switch_frame = ctk.CTkFrame(app)
    switch_frame.pack(pady=10)

    mode_switch = ctk.CTkSegmentedButton(
        switch_frame,
        values=["spegnimento", "spegnimento programmato"],
        command=lambda _: switch_mode()
    )
    mode_switch.set("spegnimento")
    mode_switch.pack()

    # UNA TANTUM
    frame_una_tantum = ctk.CTkFrame(app)

    ctk.CTkLabel(frame_una_tantum, text="Spegnimento immediato", font=("Arial", 18)).pack(pady=10)
    ctk.CTkLabel(frame_una_tantum, text="Tra quanti minuti spegnere il PC?").pack()

    entry_minuti = ctk.CTkEntry(frame_una_tantum, width=100)
    entry_minuti.insert(0, "1")
    entry_minuti.pack(pady=5)

    error_label = ctk.CTkLabel(frame_una_tantum, text="", text_color="red")
    error_label.pack()

    ctk.CTkButton(frame_una_tantum, text="Conferma", width=150,
                  command=conferma_spegnimento).pack(pady=15)

    # SCHEDULE
    frame_schedule = ctk.CTkFrame(app)

    ctk.CTkLabel(frame_schedule, text="Nome schedule:").pack(pady=(10, 0))

    schedule_name_entry = ctk.CTkEntry(frame_schedule, width=250)
    schedule_name_entry.pack(pady=5)

    days_multiselect = CTkCollapsibleMultiSelect(
        frame_schedule,
        title="Giorni",
        options=["Lunedì", "Martedì", "Mercoledì", "Giovedì", "Venerdì", "Sabato", "Domenica"]
    )
    days_multiselect.pack(fill="x", padx=10, pady=10)

    time_row = ctk.CTkFrame(frame_schedule)
    time_row.pack(pady=10)

    hour_selector = ctk.CTkOptionMenu(time_row, values=[f"{h:02d}" for h in range(24)], width=90)
    hour_selector.grid(row=0, column=0, padx=5)

    minute_selector = ctk.CTkOptionMenu(time_row, values=[f"{m:02d}" for m in range(0, 60, 5)], width=90)
    minute_selector.grid(row=0, column=1, padx=5)

    create_btn = ctk.CTkButton(frame_schedule, text="Crea Schedule",
                               width=180, command=crea_schedule)
    create_btn.pack(pady=10)

    ctk.CTkButton(frame_schedule, text="Gestisci schedule",
                  width=180, command=apri_gestione_schedule).pack(pady=(0, 20))

    switch_mode()
    app.mainloop()


if __name__ == "__main__":
    main()

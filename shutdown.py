import customtkinter as ctk
from CTkMessagebox import CTkMessagebox
import subprocess

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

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


def main():
    global entry_minuti, error_label

    app = ctk.CTk()
    app.title("Auto Shutdown")
    app.geometry("350x220")

    label = ctk.CTkLabel(app, text="Tra quanti minuti spegnere il PC?", font=("Arial", 16))
    label.pack(pady=15)

    entry_minuti = ctk.CTkEntry(app, width=80)
    entry_minuti.insert(0, "1")
    entry_minuti.pack(pady=5)

    error_label = ctk.CTkLabel(app, text="", text_color="red")
    error_label.pack()

    btn = ctk.CTkButton(app, text="Conferma", command=conferma_spegnimento)
    btn.pack(pady=20)

    app.mainloop()


if __name__ == "__main__":
    main()

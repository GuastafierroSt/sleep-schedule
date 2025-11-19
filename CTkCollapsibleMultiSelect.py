import customtkinter as ctk

class CTkCollapsibleMultiSelect(ctk.CTkFrame):
    def __init__(self, master, title="Opzioni", options=None, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)

        if options is None:
            options = []

        self.is_open = False
        self.vars = {}

        # Header (barra cliccabile)
        self.header = ctk.CTkButton(
            self,
            text=title + "  ▾",
            anchor="w",
            fg_color="#222222",
            hover_color="#333333",
            corner_radius=6,
            command=self.toggle
        )
        self.header.pack(fill="x")

        # Container che si apre/chiude
        self.container = ctk.CTkFrame(self, fg_color="#111111", corner_radius=8)

        # Aggiunta checkboxes
        for opt in options:
            var = ctk.BooleanVar(value=False)
            chk = ctk.CTkCheckBox(
                self.container,
                text=opt,
                variable=var,
                onvalue=True,
                offvalue=False,
                border_color="#888888",
                text_color="white",
                fg_color="#0099ff",
                hover_color="#444444",
                command=self.update_selected_label
            )
            chk.pack(anchor="w", pady=2, padx=10)
            self.vars[opt] = var

        # Label sotto la select (voci selezionate)
        self.selected_label = ctk.CTkLabel(
            self,
            text="Selezionati: nessuno",
            text_color="#bbbbbb",
            anchor="w"
        )
        self.selected_label.pack(fill="x", pady=(5, 0), padx=5)

    # ------------------------------
    # Apri/chiudi lista
    # ------------------------------
    def toggle(self):
        if self.is_open:
            self.container.pack_forget()
            self.header.configure(text=self.header.cget("text").replace("▴", "▾"))
        else:
            self.container.pack(fill="x", pady=5)
            self.header.configure(text=self.header.cget("text").replace("▾", "▴"))

        self.is_open = not self.is_open

    # ------------------------------
    # Aggiorna label sottostante
    # ------------------------------
    def update_selected_label(self):
        selezionati = self.get_selections()

        if not selezionati:
            self.selected_label.configure(text="Selezionati: nessuno")
        else:
            self.selected_label.configure(
                text="Selezionati: " + ", ".join(selezionati)
            )

    # ------------------------------
    # Ritorna la lista selezionata
    # ------------------------------
    def get_selections(self):
        return [opt for opt, var in self.vars.items() if var.get()]

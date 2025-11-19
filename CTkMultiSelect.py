import customtkinter as ctk

class CTkMultiSelect(ctk.CTkFrame):
    def __init__(self, master, options, title="Seleziona giorni:", **kwargs):
        super().__init__(master, fg_color="#1a1a1a", corner_radius=8, **kwargs)

        self.options = options
        self.vars = {}

        # Titolo
        self.title_label = ctk.CTkLabel(self, text=title, font=("Arial", 14))
        self.title_label.pack(pady=(5, 10))

        # Container
        self.container = ctk.CTkFrame(self, fg_color="#111111")
        self.container.pack(fill="x", padx=10, pady=5)

        # Checkboxes
        for opt in self.options:
            var = ctk.BooleanVar()
            chk = ctk.CTkCheckBox(
                self.container,
                text=opt,
                variable=var,
                onvalue=True,
                offvalue=False,
                hover_color="#444444",
                border_color="#888888",
                fg_color="#0099ff",
                text_color="white"
            )
            chk.pack(anchor="w", pady=4, padx=10)
            self.vars[opt] = var

    def get_selections(self):
        """ Ritorna le opzioni selezionate """
        return [opt for opt, var in self.vars.items() if var.get()]

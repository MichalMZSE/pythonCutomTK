import customtkinter as ctk
import json
import os

SETTINGS_FILE = "settings.json"


def load_settings():
    if os.path.exists(SETTINGS_FILE):
        try:
            with open(SETTINGS_FILE, "r") as f:
                return json.load(f)
        except:
            pass
    return {"theme": "Dark"}


def save_settings(theme):
    data = {"theme": theme}
    with open(SETTINGS_FILE, "w") as f:
        json.dump(data, f, indent=4)


settings = load_settings()

ctk.set_appearance_mode(settings["theme"])
ctk.set_default_color_theme("dark-blue")



class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Professional Settings Manager")
        self.geometry("750x450")

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)


        self.topbar = ctk.CTkFrame(self, height=60)
        self.topbar.grid(row=0, column=0, sticky="ew")

        self.title_label = ctk.CTkLabel(
            self.topbar,
            text="Settings Manager",
            font=("Arial", 20, "bold")
        )
        self.title_label.pack(side="left", padx=20, pady=10)

        self.theme_switch = ctk.CTkSegmentedButton(
            self.topbar,
            values=["Light", "Dark"],
            command=self.change_theme
        )
        self.theme_switch.pack(side="right", padx=20)

        self.theme_switch.set(settings["theme"])

        self.main_frame = ctk.CTkFrame(self)
        self.main_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=20)

        self.main_frame.grid_columnconfigure(0, weight=1)

        self.entry = ctk.CTkEntry(
            self.main_frame,
            placeholder_text="Wpisz coś do listy..."
        )
        self.entry.grid(row=0, column=0, padx=20, pady=10, sticky="ew")

        self.checkbox = ctk.CTkCheckBox(
            self.main_frame,
            text="Włącz opcję"
        )
        self.checkbox.grid(row=1, column=0, padx=20, pady=5, sticky="w")

        self.button = ctk.CTkButton(
            self.main_frame,
            text="Dodaj do listy",
            command=self.add_text
        )
        self.button.grid(row=2, column=0, padx=20, pady=10)

        self.textbox = ctk.CTkTextbox(
            self.main_frame,
            height=200
        )
        self.textbox.grid(row=3, column=0, padx=20, pady=10, sticky="nsew")

        self.textbox.insert("end", "Przykładowe dane:\n")
        self.textbox.insert("end", "- ustawienie 1\n")
        self.textbox.insert("end", "- ustawienie 2\n")


    def change_theme(self, new_theme):
        ctk.set_appearance_mode(new_theme)
        save_settings(new_theme)

    def add_text(self):
        text = self.entry.get()

        if text.strip() != "":
            self.textbox.insert("end", f"- {text}\n")
            self.entry.delete(0, "end")

app = App()
app.mainloop()
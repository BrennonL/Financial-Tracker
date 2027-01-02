import customtkinter as ctk



class YearWindow(ctk.CTkFrame):
    def __init__(self, master, year, openSelectWindow) -> None:
        super().__init__(master, fg_color="transparent")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.openSelectWindow = openSelectWindow
        self.backBtn = ctk.CTkButton(
            self,
            text="<",
            command=lambda: self.openSelectWindow()
        )
        self.backBtn.grid(row=0, column=0, sticky="nw")
        self.title = ctk.CTkLabel(
            self,
            text=f"Welcome to {year}!"
        )
        self.title.grid(row=1, column=0)

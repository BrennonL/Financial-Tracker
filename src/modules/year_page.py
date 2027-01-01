import customtkinter as ctk



class YearWindow(ctk.CTkFrame):
    def __init__(self, master, year) -> None:
        super().__init__(master, fg_color="transparent")
        self.backBtn = ctk.CTkButton(
            self,
            text="<",
            command=lambda: print("Hi")
        )
        self.backBtn.grid()
        self.title = ctk.CTkLabel(
            self,
            text=f"Welcome to {year}!"
        )

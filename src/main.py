"""
Author: Brennon Laney

"""
from modules.app import App
import customtkinter as ctk


def main():
    ctk.set_appearance_mode("dark")
    app = App()
    app.mainloop()


if __name__ == "__main__":
  main()

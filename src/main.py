
from modules.database import Database
from modules.gui import Window
import datetime
import pandas as pd
# import tkinter as tk


def main():
  window:Window = Window()
  window.createWindow()
  window.closeLoop()


if __name__ == "__main__":
  main()
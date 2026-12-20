from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.core.window import Window

Window.size = (1100, 900) # (Horizontal length, vertical length)
class FinancialTracker(BoxLayout):
  def __init__(self, **kwargs):
    super().__init__(orientation="vertical", **kwargs)

    self.addYearBtn = Button(
      text = "Add Year"
    )
    self.add_widget(self.addYearBtn)

class Window(App):
  def build(self):
    # return Label(text = "Hello there")
    return FinancialTracker()
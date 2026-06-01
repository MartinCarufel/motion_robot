import kivy
from kivy.uix.boxlayout import BoxLayout
from kivy.app import App


class MainScreen(BoxLayout):


    def __init__(self, **kwargs):
        super(MainScreen, self).__init__(**kwargs)


class MainApp(App):
    def build(self):
        return MainScreen()

if __name__ == "__main__":
    MainApp().run()

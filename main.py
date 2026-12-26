from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label


class MyApp(App):
    def build(self):
        layout = BoxLayout(orientation="vertical")

        self.label = Label(
            text="Welcome Emmanuel!",
            font_size=30
        )

        button = Button(
            text="CLICK ME",
            font_size=25
        )

        button.bind(on_press=self.change_text)

        layout.add_widget(self.label)
        layout.add_widget(button)

        return layout

    def change_text(self, instance):
        self.label.text = "Congratulations! Your App Works!"


if __name__ == "__main__":
    MyApp().run()
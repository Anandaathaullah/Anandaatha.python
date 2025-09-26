from kivy.app import App
from kivy.uix.boxlayout import BoxLayout

class Kalkulator(BoxLayout):
    def tombol_tekan(self, nilai):
        current = self.ids.input_display.text
        self.ids.input_display.text = current + nilai

    def tombol_hapus(self):
        self.ids.input_display.text = ''

    def tombol_sama(self):
        try:
            hasil = str(eval(self.ids.input_display.text))
            self.ids.input_display.text = hasil
        except Exception:
            self.ids.input_display.text = 'Error'

class KalkulatorApp(App):
    def build(self):
        return Kalkulator()

if __name__ == '__main__':
    KalkulatorApp().run()

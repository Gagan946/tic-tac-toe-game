from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.label import Label

class TicTacToe(GridLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.cols = 3
        self.current_player = "X"
        self.buttons = []
        for i in range(9):
            btn = Button(text="", font_size=40)
            btn.bind(on_press=self.on_click)
            self.add_widget(btn)
            self.buttons.append(btn)

    def on_click(self, btn):
        if btn.text == "":
            btn.text = self.current_player
            if self.check_winner():
                self.show_popup(f"🎉 Player {self.current_player} wins!")
                self.reset_board()
            elif all(b.text != "" for b in self.buttons):
                self.show_popup("It's a Tie!")
                self.reset_board()
            else:
                self.current_player = "O" if self.current_player == "X" else "X"

    def check_winner(self):
        wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
        for a,b,c in wins:
            if self.buttons[a].text == self.buttons[b].text == self.buttons[c].text != "":
                return True
        return False

    def reset_board(self):
        for b in self.buttons:
            b.text = ""
        self.current_player = "X"

    def show_popup(self, msg):
        popup = Popup(title="Game Over",
                      content=Label(text=msg, font_size=20),
                      size_hint=(0.5, 0.5))
        popup.open()

class TicTacToeApp(App):
    def build(self):
        return TicTacToe()

if __name__ == "__main__":
    TicTacToeApp().run()

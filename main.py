
import tkinter as tk
from tkinter import ttk, Button



class main_window(tk.Tk):
    def __init__(self):
        super().__init__()

        self.task1 : Button
        self.task2 : Button
        self.task3 : Button

        self.config_window()
        self.config_widgets()
    def config_window(self):
        self.title('пульт управления')
    def config_widgets(self):
        self.task1=Button(self, text='task1', command='http://127.0.0.1:5000/task1')
        self.task2=Button(self, text='task2', command='http://127.0.0.1:5000/task2')
        self.task3=Button(self, text='task3', command='http://127.0.0.1:5000/task3')
        self.pack_widgets()
    def pack_widgets(self):
        self.task1.pack()
        self.task2.pack()
        self.task3.pack()
    def run(self):
        self.mainloop()

def main():
    app=main_window()
    app.run()


if __name__=='__main__':
    main()
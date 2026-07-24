from tkinter import *
from typingapp import Typingapp
from sentences import Sentences

root = Tk()
root.geometry("500x500")
root.title('TypingSpeed App')
root.configure(background='white')

s = Sentences()
sentences = s.sentences


typetest = Typingapp(root, sentences)
typetest.calculate()













root.mainloop()
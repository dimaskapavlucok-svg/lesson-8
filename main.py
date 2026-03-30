#Завдання 3: Створіть вікно з трьома радіо-кнопками для вибору мови програми. При виборі мови, виведіть підтверджуюче повідомлення з вибраною мовою.

import tkinter as tk
from tkinter import  messagebox

def sellectLanguage():
    lang= language.get()
    messagebox.showinfo('Вибір мови', f'Ви обрали {lang}')

root = tk.Tk()
root.title('Вибір мови')
root.geometry('400x200')
language = tk.StringVar(value='Ukraine')

#додаємо стилів до заголовка

label = tk.Label(root, text='оберіть мову',font=('Arial',16,'bold'),bg='#a500b9')
label=label.pack(pady=15)

tk.Radiobutton(root, text='English', variable=language, value='english',command=sellectLanguage).pack()
tk.Radiobutton(root, text='Ukraine', variable=language, value='Ukraine',command=sellectLanguage).pack()
tk.Radiobutton(root, text='Deutsch', variable=language, value='Deutsch',command=sellectLanguage).pack()

root.mainloop()
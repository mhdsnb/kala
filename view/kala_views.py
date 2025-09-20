from tkinter import *
from etebarsanji.validation import *
import  tkinter.messagebox as msg
from data_access.data_manager import save_kala

window = Tk()

def save():
    try:
        validate_id(id.get())
        validate_title(title.get())
        validate_brand(brand.get())
        validate_price(price.get())
        save_kala(id.get(),title.get(), brand.get(), price.get(), exp.get())
        msg.showinfo("Save", "kala saved")
    except Exception as e:
        msg.showerror("Error", f"{e}")


window.title("kala App")
window.geometry("500x500")
#ID
id = StringVar()
Label(window, text="Id", font="20", background="pink").place(x=20, y=20)
Entry(window, font="2", width=12).place(x=80, y=21)
#TITLE
title = StringVar()
Label(window, text="Title", font="20",background="pink").place(x=20, y=60)
Entry(window, font="2", width=12).place(x=80, y=61)
#BRAND
brand = StringVar()
Label(window, text="Brand", font="20",background="pink").place(x=20, y=100)
Entry(window, font="2", width=12).place(x=80, y=101)
#PRICE
price = StringVar()
Label(window, text="Price", font="20",background="pink").place(x=20, y=140)
Entry(window, font="2", width=12).place(x=80, y=141)
#EXPIRE_DATE
exp = StringVar()
Label(window, text="Exp", font="20",background="pink").place(x=20, y=180)
Entry(window, font="2", width=12).place(x=80, y=181)

Button(window, text="Save kala", width=15, command=save).place(x=70, y=240)
window.mainloop()
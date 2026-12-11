import tkinter as tk
from tkinter import ttk, messagebox

root= tk.Tk()
root.title("🍕 Restaurant App 🍕")
root.geometry ('600x400')

canvas = tk.Canvas(root, width= 600, height= 400, bg= "lightyellow")
canvas.pack(fill= "both", expand= True)

items= ["Burger🍔", "Pizza🍕", "Pasta🍝"]
prices = [5,6,7]

entries= []

title= tk.Label(root, text= "📃Restaurant Menu", font= ("Arial", 20), fg= "black", bg= "lightyellow")
canvas.create_window(300, 30, window= title)

for index, item in enumerate(items):
    Label= tk.Label(root, text= item)
    canvas.create_window(200, 100 +index*70,window =Label)

    entry= ttk.Entry(root, width= 15)
    canvas.create_window(200, 130 +index*70,window =entry)

    entries.append(entry)

def order():

    total = 0

    bill = ""

    for index, item in enumerate(items):

        value = entries[index].get()



        if value.isdigit():

            qty = int(value)

        else:

            qty = 0



        status = "✅ Ordered" if qty > 0 else "❌ Not Ordered"

        total += qty * prices[index]

        bill += f"{item}: {qty} {status}\n"

    bill += f"\n💰 Total Cost = ${total}"

    messagebox.showinfo("Order Bill", bill)



button = tk.Button(root,text="🛒 Place Order",command=order,bg="limegreen",fg="white",font=("Arial", 12, "bold"))

canvas.create_window(200, 340, window=button)



footer = tk.Label(root,text="Welcome to our Restaurant!",bg="lightyellow",fg="purple",font=("Arial", 10, "bold"))

canvas.create_window(200, 420, window=footer)

root.mainloop()
    





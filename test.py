"""
from models import *
schagen = Station('Schagen')

print(schagen.name)

schagen = Station("Schagen")
arhnem = Station("Arhnem")

route = Route(schagen, arhnem, 116, 59)

print(route.start)
print(route.end)
print(route.distance)
print(route.calculate_price())
print(Station)
"""
"""
import tkinter as tk
from tkinter import ttk
root = tk.Tk()
root.title('NS (DenHelder->Maastricht)')
root.geometry("500x350+0+35")

def select(event):
    selected_reis = reis.get

tk.Label(root,text='Kies jouw reis:')
reis = ttk.Combobox(
    root,
    values=['Singel reis','Dagretour'],
    state='readonly'
)
reis.set('Singel reis')



reis.bind('<<ComboboxSelected>>',select)

root.mainloop()
"""

import tkinter as tk
from tkinter import ttk

def select(event):
    selected_item = combo_box.get()
    label.config(text="Selected Item: " + selected_item)

root = tk.Tk()
root.title("Combobox Example")

label = tk.Label(root, text="Selected Item:")
label.pack(pady=10)

# Create a Combobox widget
combo_box = ttk.Combobox(
    root,
    values=["Option 1", "Option 2", "Option 3"],
    state="readonly"
)
combo_box.pack(pady=5)

combo_box.set("Option 1")

combo_box.bind("<<ComboboxSelected>>", select)
root.mainloop()

import json
from dataclasses import field
#from NS.test import combo_box
from models import *
import tkinter as tk
from tkinter import ttk, Spinbox

with open("data.json", 'r') as f:
    data = json.load(f)

stations = {s['name'].lower():s['km'] for s in data['stations']}
stations_objects = [
    Station(s['name'], s['km'])
    for s in data['stations']
]
stations_dict = {
    s.name.lower(): s
    for s in stations_objects
}

def select(event):
    selected_reis = combo_box.get()

    korting = korting_box.get()

    #result_label.config(text='U heeft: ' + selected_reis + ' gekozen.')


root = tk.Tk()
root.title("NS (DenHelder->Maastricht)")
root.geometry("500x500+0+35")
root.resizable(height=False,width=False)
root.configure(bg='yellow')

style = ttk.Style()

style.theme_use('clam')
print("Доступні теми:", style.theme_names())

print("Поточна тема:", style.theme_use())

#root.option_add('*TCombobox*fieldBackground','blue')
#root.option_add('*TCombobox*background', 'blue')
#root.option_add('*TCombobox*foreground','yellow')
root.option_add('*TCombobox*Listbox.background','blue')
root.option_add('*TCombobox*Listbox.foreground','yellow')
root.option_add('*TCombobox*Listbox.selectBackground','yellow')
root.option_add('*TCombobox*Listbox.selectForeground','blue')

style.configure("TCombobox", fieldbackground='blue',background='blue',foreground='yellow',arrowcolor='yellow',
                bordercolor='blue', lightcolor='blue', darkcolor='blue')
style.map('TCombobox', fieldbackground=[('readonly','blue'),('focus','blue'),('active','blue')],
          foreground=[('readonly','yellow'), ('focus','yellow'), ('active','yellow')],
          background=[('active','blue'),('focus','blue')],
          arrowcolor=[('active','yellow'),('focus','yellow')],
          selectbackground=[('readonly','blue'),('focus','blue')],
          selectforeground=[('readonly','yellow'),('focus','yellow')])

style.configure('TSpinbox', fieldbackground='blue', foreground='yellow', arrowcolor='blue',)

tk.Label(root, text='Waar begin jouw reis?',bg='yellow',fg='blue').pack()
start_entry = tk.Entry(root,bg='blue',fg='yellow',insertbackground='yellow')
start_entry.pack()

tk.Label(root, text='Wat is jouw bestemmingpunt?', bg='yellow',fg='blue').pack()
end_entry = tk.Entry(root,bg='blue',fg='yellow',insertbackground='yellow')
end_entry.pack()

tk.Label(root,text='Kies jouw reis:',bg='yellow',fg='blue').pack()
combo_box = ttk.Combobox(root,style='TCombobox', values=['Enkel reis','Dagretour'],state='readonly',width=18)
combo_box.pack()
combo_box.current(0)
combo_box.bind("<<ComboboxSelected>>", select)
tk.Label(root,text='Heeft u korting?', bg='yellow', fg='blue').pack()
korting_box = ttk.Combobox(root,style='TCombobox', values=['Nee','40%'], state='readonly', width=18)
korting_box.pack()
korting_box.current(0)
korting_box.bind('<<ComboboxSelected>>', select)

tk.Label(root,text='Hoeveel kaartjes heeft u nodig?',bg='yellow',fg='blue').pack()

spinbox = Spinbox(root, from_=1, to=20,width=19 ,bg='blue',fg='yellow', buttonbackground='blue' )
spinbox.pack()

result_label = tk.Label(root,text='', justify="left", wraplength=480)
result_label.pack(pady=20)
result_label.configure(bg='yellow',fg='blue')

def calculate_route():
    ticket_type = combo_box.get()
    korting = korting_box.get()
    aantal = int(spinbox.get())
    start_input = start_entry.get().lower()
    end_input = end_entry.get().lower()
    if start_input in stations_dict and end_input in stations_dict:
        start_station = stations_dict[start_input]
        end_station = stations_dict[end_input]

        route = Route(start_station, end_station,ticket_type,korting,aantal, stations_objects)

        station_names = '->'.join(
            s.name for s in route.journey_stations()
        )

        result = (

            f"Route: {station_names}\n"
            f"Distance: {route.distance:.1f} km\n"
            f"{route.time_text}\n"
            f"Ticket: {ticket_type}\n"
            f"Aantal kaartjes: {aantal}\n"
            f"Korting: {korting}\n"
            f"Price: €{route.calculate_price():.2f}\n"
        )
        result_label.config(text=result)
    else:
        result = ("Station not found")
        result_label.config(text=result)

tk.Button(root, text='Calculate', command=calculate_route,bg='blue',fg='yellow').pack()
tk.mainloop()

#for s in data['stations']:
#    stations[s['name']] = s['km']
"""
print(stations)
start_input = input('Waar begin jouw reis?').lower()
end_input = input('Wat is jouw bestemmingpunt?').lower()

if start_input in stations_dict and end_input in stations_dict:
    start_station = stations_dict[start_input]
    end_station = stations_dict[end_input]

    route = Route(start_station,end_station,stations_objects)

    print(route)
else:
    print("Station not found")
"""

"""
base = 2.0
price_per_km = 0.25
speed = 90

stations_names = [s['name'] for s in data['stations']]
stations_list = [s['name'].lower() for s in data['stations']]
start_idx = stations_list.index(start_input)
end_idx = stations_list.index(end_input)

if start_idx<end_idx:
    journey_stations = stations_names[start_idx:end_idx+1]
else:
    journey_stations = stations_names[end_idx:start_idx+1][::-1]

if start_input in stations and end_input in stations:
    distance = abs(
        stations[start_input] - stations[end_input]
    )
    price = base + distance * price_per_km
    time = distance / speed * 60
    print("Route:", " → ".join(journey_stations))
    print("Distance:", distance, "km")
    print(f'Price: €{price:.2f}')
    if time //60 >1:
        hour = 'hours'
        print(f'Time: {time // 60:.0f} {hour} and {time % 60:.0f} minutes')
    elif time // 60 == 1:
        hour = 'hour'
        print(f'Time: {time // 60:.0f} {hour} and {time % 60:.0f} minutes')
    else:
        print(f'Time: {time % 60:.0f} minutes')
#    print(f'Time: {time // 60:.0f} {hour} and {time % 60:.0f} minutes')
else:
    print("Station not found")
"""
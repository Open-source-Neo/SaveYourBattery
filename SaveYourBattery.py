#!/usr/bin/python3

import tkinter as tk
import psutil
import subprocess
from tkinter import simpledialog

root = tk.Tk()
root.geometry("300x200")
root.title("SaveYourBattery")

label = tk.Label(root, text="SaveYourBattery", font=('Ubuntu', 18))
label.pack(padx=20, pady=20)

def send_notification(title, message):
    subprocess.run(['notify-send', title, message])

def chiedi_valore(messaggio):
    return simpledialog.askinteger("Input", messaggio, parent=root)

def battery_notification():
    battery = psutil.sensors_battery()
    

    if battery is not None:
        if battery.percent <= int_min:
            send_notification("Too low", f"Battery level is at {battery.percent}%.")
            
        if battery.percent >= int_max:
            send_notification("Too high", f"Battery level is at {battery.percent}%.")
            
    # Ripete il controllo ogni 10 secondi (allineato con 'battery = ...')
    root.after(10000, battery_notification)

button = tk.Button(root, text="Exit", command=root.destroy)
button.pack()

int_min = chiedi_valore("Enter the lowest battery percentage")
int_max = chiedi_valore("Enter the highest battery percentage")

# Avvia il controllo solo se l'utente ha inserito entrambi i numeri
if int_min is not None and int_max is not None:
    battery_notification()

root.mainloop()

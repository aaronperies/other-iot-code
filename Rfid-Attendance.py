# -*- coding: utf-8 -*-
"""
Created on Fri May 23 16:43:27 2025

@author: Aaron
"""

import customtkinter as ctk
from tkinter import messagebox
from PIL import Image
import serial
import requests

#--CONFIG--#
API_URL = "http://192.168.1.100:3000/api/employees"
EMPID_GEN_URL ="http://192.168.1.100:3000/api/employees/generate-id"
SERIAL_PORT = "COM3"
BAUD_RATE = 9600

#--CustomTkinter Setup--#
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

app=ctk.CTk()
app.title("EWIS HR RFID Enrollment")
app.geometry("520x480")
app.resizable(False,False)

emp_id_var = ctk.StringVar()
name_var = ctk.StringVar()
manual_enabled = ctk.BooleanVar()

#------functions-----#
def fetch_generated_empId():
    try:
        response = requests.get(EMPID_GEN_URL)
        
        if response.status_code == 200:
            emp_id = response.json().get("empId","")
            emp_id_var.set(emp_id)
        else:
            messagebox.showerror("API Error", f"Failed to generate EMPID:\n{response.text}")
        
    except Exception as e:
        messagebox.showerror("Request Error", f"Could not reach EMPID generator:\n{e}")

def write_data_to_tag():
    emp_id = emp_id_var.get().strip()
    
    if not emp_id:
        messagebox.showwarning("Missing Data", "Please enter an Employee ID.")
        return
    try:
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=2)
        ser.write((emp_id + '\n').encode('utf-8'))
        ser.close()
        messagebox.showinfo("Success", f"EMP ID {emp_id} written to tag.")
        
    except Exception as e:
        messagebox.showerror("Serial Error", f"Could not write to tag:\n{e}")
        
def register_employee():
    emp_id = emp_id_var.get().strip()
    name = name_var.get().strip()
    
    if not emp_id or not name:
        messagebox.showwarning("Missing Data", "Please enter both Employee ID and Name.")
        return
    
    payload = {"empId":emp_id, "name":name}
    
    try:
        response = requests.post(API_URL, json=payload)
        
        if response.status_code == 201:
            messagebox.showinfo("Success", f"Employee {name} registered.")
            
        else:
            messagebox.showerror("API Error", f"Failed to register: {response.text}")
    except Exception as e:
        messagebox.showerror("Request Error", f"Could not reach API:\n{e}")
        
def toggle_empId_edit():
    entry_empid.configure(state="normal" if manual_enabled.get() else "readonly")
    
def toggle_theme():
    current = ctk.get_appearance_mode()
    ctk.set_appearance_mode("Light" if current == "Dark" else "Dark")
    
#-----Layout-----#
main_frame = ctk.CTkFrame(app)
main_frame.pack(pady=20, padx=20, fill="both", expand=True)

#-----Logo-----#
try:
    logo = ctk.CTkImage(Image.open("ewis-green-logo.jpg"), size=(160,80))
    ctk.CTkLabel(main_frame, text="", image=logo).pack(pady=(10,5))
except Exception:
    ctk.CTkLabel(main_frame, text="[Logo Missing]", font=("Arial", 16)).pack(pady=(10,5))

#-----theme toggle-----#
theme_button = ctk.CTkButton(main_frame, text="Toggle Dark/Light Mode", command=toggle_theme, width=180)
theme_button.pack(pady=(0,15))

#-----Employee ID Entry-----#
ctk.CTkLabel(main_frame, text="Employee ID", font=ctk.CTkFont(size=16)).pack()
entry_empid = ctk.CTkEntry(main_frame, textvariable=emp_id_var, width=280, state="readonly")
entry_empid.pack()

ctk.CTkCheckBox(main_frame, text="Edit ID manually", variable=manual_enabled, command=toggle_empId_edit).pack(pady=(5,15))

#-----Name Entry-----#
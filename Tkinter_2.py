import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

def create_db():
    conn = sqlite3.connect("nilai_siswa.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS nilai_siswa (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_siswa TEXT NOT NULL,
            biologi INTEGER NOT NULL,
            fisika INTEGER NOT NULL,
            inggris INTEGER NOT NULL,
            prediksi_fakultas TEXT NOT NULL      
        )
    """)
    conn.commit()
    conn.close()

create_db()

def prediksi_fakultas(biologi, fisika, inggris):
    if biologi > fisika and biologi > inggris:
        return "Kedokteran"
    elif fisika > biologi and fisika > inggris:
        return "Teknik"
    elif inggris > biologi and inggris > fisika:
        return "Bahasa"
    else:
        return "Tidak Dapat Ditentukan"
    
def submit_nilai():
    nama = entry_nama.get().strip()
    try:
        bio = int(entry_bio.get())
        fis = int(entry_fis.get())
        ing = int(entry_ing.get())
    except ValueError:
        messagebox.showerror("Error", "Nilai harus berupa angka!")
        return
    
    if not nama:
        messagebox.showerror("Error", "Nama siswa tidak boleh kosong!")
        return
    
    hasil_prediksi = prediksi_fakultas(bio, fis, ing)

    conn = sqlite3.connect("nilai_siswa.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO nilai_siswa (nama_siswa, biologi, fisika, inggris, prediksi_fakultas)
        VALUES (?, ?, ?, ?, ?)       
    """, (nama, bio, fis, ing, hasil_prediksi))
    conn.commit()
    conn.close()

    load_data()

    entry_nama.delete(0, tk.END)
    entry_bio.delete(0, tk.END)
    entry_fis.delete(0, tk.END)
    entry_ing.delete(0, tk.END)

def clear_fields():
    entry_nama.delete(0, tk.END)
    entry_bio.delete(0, tk.END)
    entry_fis.delete(0, tk.END)
    entry_ing.delete(0, tk.END)

def load_data():
    for row in table.get_children():
        table.delete(row)

    conn = sqlite3.connect("nilai_siswa.db")
    cursor = conn.cursor()
    cursor.execute("SELECT nama_siswa, biologi, fisika, inggris, prediksi_fakultas FROM nilai_siswa")
    rows = cursor.fetchall()
    conn.close()

    for r in rows:
        table.insert("", "end", values=r)

root = tk.Tk()
root.title("Prediksi Fakultas Siswa")
root.geometry("800x400")
root.configure(bg="white")

frame_input = tk.LabelFrame(root, text="Form Input", padx=10, pady=10, bg="white")
frame_input.place(x=10, y=10, width=300, height=350)

tk.Label(frame_input, text="Nama Siswa:", bg="white").pack(anchor="w")
entry_nama = tk.Entry(frame_input)
entry_nama.pack(fill="x")

tk.Label(frame_input, text="Nilai (0-100):", bg="white").pack(anchor="w", pady=(10,0))

frm_nilai = tk.Frame(frame_input, bg="white")
frm_nilai.pack()

tk.Label(frm_nilai, text="Biologi", bg="white").grid(row=0, column=0)
entry_bio = tk.Entry(frm_nilai, width=5)
entry_bio.grid(row=1, column=0)

tk.Label(frm_nilai, text="Fisika", bg="white").grid(row=0, column=1, padx=10)
entry_fis = tk.Entry(frm_nilai, width=5)
entry_fis.grid(row=1, column=1, padx=10)

tk.Label(frm_nilai, text="Inggris", bg="white").grid(row=0, column=2)
entry_ing = tk.Entry(frm_nilai, width=5)
entry_ing.grid(row=1, column=2)

tk.Button(frame_input, text="Submit", width=20, command=submit_nilai).pack(pady=15)
tk.Button(frame_input, text="Clear", width=20, command=clear_fields).pack()

frame_table = tk.LabelFrame(root, text="Data Tersimpan", padx=10, pady=10, bg="white")
frame_table.place(x=320, y=10, width=460, height=350)

columns = ("nama", "bio", "fis", "ing", "prediksi")
table = ttk.Treeview(frame_table, columns=columns, show="headings")

for col in columns:
    table.heading(col, text=col.capitalize())
    table.column(col, width=90)

table.pack(fill="both", expand=True)

load_data()

root.mainloop()
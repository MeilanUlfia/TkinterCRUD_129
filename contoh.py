import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3

# ---------------------------
#   DATABASE
# ---------------------------

def koneksi():
    con = sqlite3.connect("nilai_siswa.db")
    return con

def create_table():
    con = koneksi()
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS nilai_siswa (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_siswa TEXT NOT NULL,
            biologi INTEGER NOT NULL,
            fisika INTEGER NOT NULL,
            inggris INTEGER NOT NULL,
            prediksi_fakultas TEXT NOT NULL
        )
    """)
    con.commit()
    con.close()

def insert_nilai(nama, bio, fis, ing, prediksi):
    con = koneksi()
    cur = con.cursor()
    cur.execute("""
        INSERT INTO nilai_siswa (nama_siswa, biologi, fisika, inggris, prediksi_fakultas)
        VALUES (?, ?, ?, ?, ?)
    """, (nama, bio, fis, ing, prediksi))
    con.commit()
    con.close()


# ---------------------------
#   LOGIKA PREDIKSI
# ---------------------------

def prediksi_fakultas(biologi, fisika, inggris):
    if biologi > fisika and biologi > inggris:
        return "Kedokteran"
    elif fisika > biologi and fisika > inggris:
        return "Teknik"
    elif inggris > biologi and inggris > fisika:
        return "Bahasa"
    else:
        return "Tidak Dapat Ditentukan"


# ---------------------------
#   GUI TKINTER
# ---------------------------

class PrediksiApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Prediksi Fakultas Siswa")
        self.geometry("500x520")
        self.configure(bg="#282a36")

        title = tk.Label(self, text="📊 Prediksi Fakultas",
                         font=("Helvetica", 18, "bold"), fg="#ff79c6", bg="#282a36")
        title.pack(pady=10)

        frm = tk.Frame(self, bg="#282a36")
        frm.pack(pady=10)

        # --- ENTRY FIELDS ---
        self.ent_nama = self.create_entry(frm, "Nama Siswa")
        self.ent_bio = self.create_entry(frm, "Nilai Biologi")
        self.ent_fis = self.create_entry(frm, "Nilai Fisika")
        self.ent_ing = self.create_entry(frm, "Nilai Inggris")

        # --- SUBMIT BUTTON ---
        self.btn_submit = tk.Button(self, text="Submit Nilai",
                                    command=self.submit_data,
                                    bg="#44475a", fg="black",
                                    width=20, height=2,
                                    font=("Helvetica", 12, "bold"),
                                    relief="flat", cursor="hand2")
        self.btn_submit.pack(pady=20)

        self.btn_submit.bind("<Enter>", lambda e: self.hover(self.btn_submit, "#50fa7b"))
        self.btn_submit.bind("<Leave>", lambda e: self.hover(self.btn_submit, "#44475a"))

        # --- TABLE VIEW ---
        cols = ("id", "nama", "bio", "fis", "ing", "prediksi")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=8)
        for c in cols:
            self.tree.heading(c, text=c.upper())
            self.tree.column(c, width=80)

        self.tree.pack(padx=10, pady=10)

        self.read_data()

    # Create entry
    def create_entry(self, parent, text):
        label = tk.Label(parent, text=text, fg="white", bg="#282a36", font=("Helvetica", 11))
        label.pack(pady=(5, 0))
        entry = tk.Entry(parent, font=("Helvetica", 11), bg="#44475a",
                         fg="white", insertbackground="white", relief="flat", width=30)
        entry.pack(pady=3)
        return entry

    def hover(self, btn, color):
        btn["bg"] = color

    # Fungsi submit nilai
    def submit_data(self):
        nama = self.ent_nama.get().strip()
        if not nama:
            messagebox.showerror("Error", "Nama tidak boleh kosong!")
            return
        
        try:
            bio = int(self.ent_bio.get())
            fis = int(self.ent_fis.get())
            ing = int(self.ent_ing.get())
        except:
            messagebox.showerror("Error", "Nilai harus berupa angka!")
            return

        hasil_pred = prediksi_fakultas(bio, fis, ing)

        insert_nilai(nama, bio, fis, ing, hasil_pred)
        messagebox.showinfo("Hasil Prediksi", f"Prediksi Fakultas: {hasil_pred}")

        self.clear_form()
        self.read_data()

    def clear_form(self):
        self.ent_nama.delete(0, tk.END)
        self.ent_bio.delete(0, tk.END)
        self.ent_fis.delete(0, tk.END)
        self.ent_ing.delete(0, tk.END)

    def read_data(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        con = koneksi()
        cur = con.cursor()
        cur.execute("SELECT * FROM nilai_siswa ORDER BY id")
        rows = cur.fetchall()
        con.close()

        for r in rows:
            self.tree.insert("", tk.END, values=r)


# ---------------------------
#   RUN PROGRAM
# ---------------------------

create_table()

if __name__ == "__main__":
    app = PrediksiApp()
    app.mainloop()

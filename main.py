import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
import customtkinter as ctk

import database as db


ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


class AbsensiApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        db.init_db()
        self.title("SiHadir - Absensi Mahasiswa")
        self.geometry("1120x720")
        self.minsize(920, 620)
        self.configure(fg_color="#F4F7FB")

        header = ctk.CTkFrame(self, corner_radius=0, fg_color="#163B65", height=82)
        header.pack(fill="x")
        header.pack_propagate(False)
        ctk.CTkLabel(header, text="SiHadir", text_color="white",
                     font=ctk.CTkFont(size=26, weight="bold")).pack(
                         side="left", padx=28, pady=18)
        ctk.CTkLabel(header, text="Sistem Informasi Absensi Mahasiswa",
                     text_color="#DCEBFA", font=ctk.CTkFont(size=14)).pack(
                         side="left", padx=8, pady=22)

        self.tabs = ctk.CTkTabview(self, fg_color="#F4F7FB")
        self.tabs.pack(fill="both", expand=True, padx=22, pady=18)
        self.tab_dashboard = self.tabs.add("Dashboard")
        self.tab_students = self.tabs.add("Data Mahasiswa")
        self.tab_attendance = self.tabs.add("Catat Absensi")
        self.tab_report = self.tabs.add("Rekap Absensi")

        self.build_dashboard()
        self.build_students()
        self.build_attendance()
        self.build_report()
        self.refresh_all()

    def heading(self, parent, title, subtitle):
        ctk.CTkLabel(parent, text=title, font=ctk.CTkFont(size=23, weight="bold"),
                     text_color="#18324F").pack(anchor="w", padx=18, pady=(18, 2))
        ctk.CTkLabel(parent, text=subtitle, font=ctk.CTkFont(size=13),
                     text_color="#64748B").pack(anchor="w", padx=18, pady=(0, 14))

    def build_dashboard(self):
        self.heading(self.tab_dashboard, "Dashboard", "Ringkasan data kehadiran mahasiswa.")
        self.cards = ctk.CTkFrame(self.tab_dashboard, fg_color="transparent")
        self.cards.pack(fill="x", padx=12, pady=12)
        self.card_values = {}
        for key, label in (("students", "Total Mahasiswa"),
                           ("records", "Catatan Absensi"),
                           ("present", "Total Hadir")):
            card = ctk.CTkFrame(self.cards, corner_radius=14, fg_color="white")
            card.pack(side="left", fill="both", expand=True, padx=7, pady=5)
            ctk.CTkLabel(card, text=label, text_color="#64748B",
                         font=ctk.CTkFont(size=14)).pack(anchor="w", padx=18, pady=(18, 4))
            value = ctk.CTkLabel(card, text="0", text_color="#163B65",
                                 font=ctk.CTkFont(size=32, weight="bold"))
            value.pack(anchor="w", padx=18, pady=(0, 18))
            self.card_values[key] = value
        ctk.CTkLabel(self.tab_dashboard,
                     text="Gunakan tab Data Mahasiswa untuk mengelola mahasiswa, lalu Catat Absensi untuk memasukkan kehadiran.",
                     wraplength=800, justify="left", text_color="#475569",
                     font=ctk.CTkFont(size=14)).pack(anchor="w", padx=22, pady=24)

    def make_table(self, parent, columns, headings, height=12):
        frame = ctk.CTkFrame(parent, fg_color="white", corner_radius=12)
        frame.pack(fill="both", expand=True, padx=18, pady=10)
        table = ttk.Treeview(frame, columns=columns, show="headings", height=height)
        for col, heading in zip(columns, headings):
            table.heading(col, text=heading)
            table.column(col, width=140, anchor="center")
        scroll = ttk.Scrollbar(frame, orient="vertical", command=table.yview)
        table.configure(yscrollcommand=scroll.set)
        table.pack(side="left", fill="both", expand=True, padx=(10, 0), pady=10)
        scroll.pack(side="right", fill="y", padx=(0, 8), pady=10)
        return table

    def build_students(self):
        self.heading(self.tab_students, "Data Mahasiswa", "Tambahkan dan kelola data mahasiswa.")
        form = ctk.CTkFrame(self.tab_students, fg_color="white", corner_radius=12)
        form.pack(fill="x", padx=18, pady=8)
        self.nim_entry = ctk.CTkEntry(form, placeholder_text="NIM")
        self.name_entry = ctk.CTkEntry(form, placeholder_text="Nama mahasiswa")
        self.program_entry = ctk.CTkEntry(form, placeholder_text="Program studi")
        for widget in (self.nim_entry, self.name_entry, self.program_entry):
            widget.pack(side="left", fill="x", expand=True, padx=8, pady=14)
        ctk.CTkButton(form, text="Tambah", command=self.add_student).pack(
            side="left", padx=8, pady=14)
        ctk.CTkButton(form, text="Hapus Terpilih", fg_color="#B42318",
                      hover_color="#8F1D14", command=self.remove_student).pack(
                          side="left", padx=8, pady=14)
        self.students_table = self.make_table(
            self.tab_students, ("id", "nim", "name", "program"),
            ("ID", "NIM", "Nama", "Program Studi"))

    def build_attendance(self):
        self.heading(self.tab_attendance, "Catat Absensi", "Pilih mahasiswa, tanggal, dan status kehadiran.")
        form = ctk.CTkFrame(self.tab_attendance, fg_color="white", corner_radius=12)
        form.pack(fill="x", padx=18, pady=10)
        self.student_choice = ctk.CTkComboBox(form, values=["Belum ada mahasiswa"], width=250)
        self.student_choice.pack(side="left", padx=10, pady=16)
        self.date_entry = ctk.CTkEntry(form, placeholder_text="Tanggal YYYY-MM-DD", width=170)
        self.date_entry.insert(0, date.today().isoformat())
        self.date_entry.pack(side="left", padx=10, pady=16)
        self.status_choice = ctk.CTkComboBox(form, values=list(db.STATUSES), width=130)
        self.status_choice.set("Hadir")
        self.status_choice.pack(side="left", padx=10, pady=16)
        self.note_entry = ctk.CTkEntry(form, placeholder_text="Keterangan (opsional)", width=220)
        self.note_entry.pack(side="left", padx=10, pady=16)
        ctk.CTkButton(form, text="Simpan Absensi", command=self.save_attendance).pack(
            side="left", padx=10, pady=16)
        self.attendance_table = self.make_table(
            self.tab_attendance, ("id", "date", "nim", "name", "status", "note"),
            ("ID", "Tanggal", "NIM", "Nama", "Status", "Keterangan"))

    def build_report(self):
        self.heading(self.tab_report, "Rekap Absensi", "Daftar seluruh catatan kehadiran yang tersimpan.")
        ctk.CTkButton(self.tab_report, text="Perbarui Rekap",
                      command=self.refresh_all).pack(anchor="e", padx=20, pady=4)
        self.report_table = self.make_table(
            self.tab_report, ("date", "nim", "name", "status", "note"),
            ("Tanggal", "NIM", "Nama", "Status", "Keterangan"))

    def add_student(self):
        try:
            db.add_student(self.nim_entry.get(), self.name_entry.get(),
                           self.program_entry.get())
            for entry in (self.nim_entry, self.name_entry, self.program_entry):
                entry.delete(0, "end")
            self.refresh_all()
            messagebox.showinfo("Berhasil", "Data mahasiswa berhasil ditambahkan.")
        except Exception as exc:
            messagebox.showerror("Tidak dapat menambahkan", str(exc))

    def remove_student(self):
        selected = self.students_table.selection()
        if not selected:
            messagebox.showwarning("Pilih data", "Pilih mahasiswa yang ingin dihapus.")
            return
        student_id = int(self.students_table.item(selected[0], "values")[0])
        if messagebox.askyesno("Konfirmasi", "Hapus mahasiswa dan seluruh riwayat absensinya?"):
            db.delete_student(student_id)
            self.refresh_all()

    def save_attendance(self):
        choice = self.student_choice.get()
        if not choice or choice == "Belum ada mahasiswa":
            messagebox.showwarning("Data kosong", "Tambahkan mahasiswa terlebih dahulu.")
            return
        try:
            student_id = int(choice.split(" | ")[0])
            db.record_attendance(student_id, self.date_entry.get(),
                                 self.status_choice.get(), self.note_entry.get())
            self.note_entry.delete(0, "end")
            self.refresh_all()
            messagebox.showinfo("Berhasil", "Absensi berhasil disimpan.")
        except Exception as exc:
            messagebox.showerror("Tidak dapat menyimpan", str(exc))

    def fill_table(self, table, rows):
        for item in table.get_children():
            table.delete(item)
        for row in rows:
            table.insert("", "end", values=row)

    def refresh_all(self):
        students = db.list_students()
        self.fill_table(self.students_table, students)
        choices = [f"{row[0]} | {row[1]} - {row[2]}" for row in students]
        self.student_choice.configure(values=choices or ["Belum ada mahasiswa"])
        if choices and self.student_choice.get() not in choices:
            self.student_choice.set(choices[0])
        elif not choices:
            self.student_choice.set("Belum ada mahasiswa")
        attendance = db.list_attendance()
        self.fill_table(self.attendance_table, attendance)
        self.fill_table(self.report_table, [row[1:] for row in attendance])
        counts = db.dashboard_counts()
        for key, value in counts.items():
            self.card_values[key].configure(text=str(value))


if __name__ == "__main__":
    app = AbsensiApp()
    app.mainloop()

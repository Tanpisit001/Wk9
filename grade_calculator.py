# -*- coding: utf-8 -*-
"""
โปรแกรมรวมคะแนนและตัดเกรดนักศึกษา
วิชา Basic Computer Programming
จำนวนนักศึกษา 20 คน
คะแนนที่ใช้: Midterm + Final
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv

NUM_STUDENTS = 20

# ---------- เกณฑ์การตัดเกรด (ปรับได้ตามต้องการ) ----------
# คะแนนเต็ม = Midterm(50) + Final(50) = 100
GRADE_CRITERIA = [
    (80, 100, "A"),
    (75, 79.99, "B+"),
    (70, 74.99, "B"),
    (65, 69.99, "C+"),
    (60, 64.99, "C"),
    (55, 59.99, "D+"),
    (50, 54.99, "D"),
    (0, 49.99, "F"),
]

MAX_MIDTERM = 50
MAX_FINAL = 50


def get_grade(total):
    for low, high, grade in GRADE_CRITERIA:
        if low <= total <= high:
            return grade
    return "-"


class GradeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("โปรแกรมรวมคะแนนและตัดเกรด - Basic Computer Programming")
        self.root.geometry("900x650")
        self.root.resizable(False, False)

        self.name_entries = []
        self.midterm_entries = []
        self.final_entries = []
        self.total_labels = []
        self.grade_labels = []

        self.build_header()
        self.build_table()
        self.build_buttons()
        self.build_summary()

    # ---------------- ส่วนหัวโปรแกรม ----------------
    def build_header(self):
        header = tk.Frame(self.root, bg="#2c3e50", height=70)
        header.pack(fill="x")
        header.pack_propagate(False)

        title = tk.Label(
            header,
            text="ระบบรวมคะแนนและตัดเกรด",
            font=("TH Sarabun New", 22, "bold"),
            bg="#2c3e50",
            fg="white",
        )
        title.pack(pady=(5, 0))

        subtitle = tk.Label(
            header,
            text="วิชา Basic Computer Programming  |  คะแนน Midterm (50) + Final (50) = 100 คะแนน",
            font=("TH Sarabun New", 12),
            bg="#2c3e50",
            fg="#ecf0f1",
        )
        subtitle.pack()

    # ---------------- ตารางกรอกคะแนน ----------------
    def build_table(self):
        container = tk.Frame(self.root)
        container.pack(fill="both", expand=True, padx=10, pady=10)

        # Canvas + Scrollbar เผื่อจอเล็ก
        canvas = tk.Canvas(container, borderwidth=0, highlightthickness=0)
        scrollbar = tk.Scrollbar(container, orient="vertical", command=canvas.yview)
        self.table_frame = tk.Frame(canvas)

        self.table_frame.bind(
            "<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        canvas.create_window((0, 0), window=self.table_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # หัวตาราง
        headers = ["ลำดับ", "ชื่อ-สกุล", "Midterm (50)", "Final (50)", "รวม (100)", "เกรด"]
        widths = [6, 28, 12, 12, 10, 8]
        for col, (h, w) in enumerate(zip(headers, widths)):
            lbl = tk.Label(
                self.table_frame,
                text=h,
                font=("TH Sarabun New", 13, "bold"),
                bg="#34495e",
                fg="white",
                width=w,
                relief="ridge",
                bd=1,
            )
            lbl.grid(row=0, column=col, sticky="nsew")

        # แถวข้อมูลนักศึกษา 20 คน
        for i in range(NUM_STUDENTS):
            row = i + 1

            tk.Label(
                self.table_frame, text=str(row), width=6, relief="ridge", bd=1
            ).grid(row=row, column=0, sticky="nsew")

            name_var = tk.Entry(self.table_frame, width=28, justify="left")
            name_var.grid(row=row, column=1, sticky="nsew")
            name_var.insert(0, f"นักศึกษาคนที่ {row}")
            self.name_entries.append(name_var)

            mid_var = tk.Entry(self.table_frame, width=12, justify="center")
            mid_var.grid(row=row, column=2, sticky="nsew")
            self.midterm_entries.append(mid_var)

            fin_var = tk.Entry(self.table_frame, width=12, justify="center")
            fin_var.grid(row=row, column=3, sticky="nsew")
            self.final_entries.append(fin_var)

            total_lbl = tk.Label(
                self.table_frame, text="-", width=10, relief="ridge", bd=1, bg="#ecf0f1"
            )
            total_lbl.grid(row=row, column=4, sticky="nsew")
            self.total_labels.append(total_lbl)

            grade_lbl = tk.Label(
                self.table_frame,
                text="-",
                width=8,
                relief="ridge",
                bd=1,
                bg="#ecf0f1",
                font=("TH Sarabun New", 12, "bold"),
            )
            grade_lbl.grid(row=row, column=5, sticky="nsew")
            self.grade_labels.append(grade_lbl)

    # ---------------- ปุ่มควบคุม ----------------
    def build_buttons(self):
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(fill="x", padx=10, pady=(0, 5))

        calc_btn = tk.Button(
            btn_frame,
            text="คำนวณเกรด",
            font=("TH Sarabun New", 13, "bold"),
            bg="#27ae60",
            fg="white",
            width=15,
            command=self.calculate_grades,
        )
        calc_btn.pack(side="left", padx=5)

        clear_btn = tk.Button(
            btn_frame,
            text="ล้างข้อมูล",
            font=("TH Sarabun New", 13, "bold"),
            bg="#e74c3c",
            fg="white",
            width=15,
            command=self.clear_all,
        )
        clear_btn.pack(side="left", padx=5)

        export_btn = tk.Button(
            btn_frame,
            text="Export เป็น CSV",
            font=("TH Sarabun New", 13, "bold"),
            bg="#2980b9",
            fg="white",
            width=15,
            command=self.export_csv,
        )
        export_btn.pack(side="left", padx=5)

    # ---------------- สรุปผลรวม ----------------
    def build_summary(self):
        self.summary_var = tk.StringVar(value="ยังไม่ได้คำนวณ")
        summary_lbl = tk.Label(
            self.root,
            textvariable=self.summary_var,
            font=("TH Sarabun New", 12),
            fg="#2c3e50",
        )
        summary_lbl.pack(pady=(0, 10))

    # ---------------- ฟังก์ชันคำนวณ ----------------
    def calculate_grades(self):
        grade_count = {g: 0 for _, _, g in GRADE_CRITERIA}
        valid_count = 0
        sum_total = 0

        for i in range(NUM_STUDENTS):
            mid_text = self.midterm_entries[i].get().strip()
            fin_text = self.final_entries[i].get().strip()

            if mid_text == "" and fin_text == "":
                self.total_labels[i].config(text="-")
                self.grade_labels[i].config(text="-", bg="#ecf0f1")
                continue

            try:
                mid = float(mid_text) if mid_text != "" else 0
                fin = float(fin_text) if fin_text != "" else 0
            except ValueError:
                messagebox.showerror(
                    "ข้อมูลไม่ถูกต้อง",
                    f"แถวที่ {i + 1}: กรุณากรอกคะแนนเป็นตัวเลขเท่านั้น",
                )
                return

            if not (0 <= mid <= MAX_MIDTERM):
                messagebox.showerror(
                    "คะแนนเกินขอบเขต",
                    f"แถวที่ {i + 1}: คะแนน Midterm ต้องอยู่ระหว่าง 0-{MAX_MIDTERM}",
                )
                return
            if not (0 <= fin <= MAX_FINAL):
                messagebox.showerror(
                    "คะแนนเกินขอบเขต",
                    f"แถวที่ {i + 1}: คะแนน Final ต้องอยู่ระหว่าง 0-{MAX_FINAL}",
                )
                return

            total = mid + fin
            grade = get_grade(total)

            self.total_labels[i].config(text=f"{total:.2f}")
            self.grade_labels[i].config(text=grade, bg=self.grade_color(grade))

            grade_count[grade] += 1
            valid_count += 1
            sum_total += total

        if valid_count == 0:
            self.summary_var.set("กรุณากรอกคะแนนอย่างน้อย 1 คนก่อนคำนวณ")
            return

        avg = sum_total / valid_count
        summary_text = f"จำนวนนักศึกษาที่กรอกคะแนน: {valid_count}/{NUM_STUDENTS} คน   |   คะแนนเฉลี่ย: {avg:.2f}   |   "
        summary_text += "   ".join([f"{g}: {c}" for g, c in grade_count.items() if c > 0])
        self.summary_var.set(summary_text)

    def grade_color(self, grade):
        colors = {
            "A": "#a8e6a3",
            "B+": "#c9e6a3",
            "B": "#e6dfa3",
            "C+": "#e6c8a3",
            "C": "#e6b8a3",
            "D+": "#e6a3a3",
            "D": "#f0a3d9",
            "F": "#ff8080",
        }
        return colors.get(grade, "#ecf0f1")

    # ---------------- ล้างข้อมูล ----------------
    def clear_all(self):
        if not messagebox.askyesno("ยืนยัน", "ต้องการล้างข้อมูลทั้งหมดหรือไม่?"):
            return
        for i in range(NUM_STUDENTS):
            self.midterm_entries[i].delete(0, tk.END)
            self.final_entries[i].delete(0, tk.END)
            self.total_labels[i].config(text="-")
            self.grade_labels[i].config(text="-", bg="#ecf0f1")
        self.summary_var.set("ยังไม่ได้คำนวณ")

    # ---------------- ส่งออกเป็นไฟล์ CSV ----------------
    def export_csv(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")],
            title="บันทึกไฟล์ผลคะแนน",
        )
        if not file_path:
            return

        try:
            with open(file_path, "w", newline="", encoding="utf-8-sig") as f:
                writer = csv.writer(f)
                writer.writerow(["ลำดับ", "ชื่อ-สกุล", "Midterm", "Final", "รวม", "เกรด"])
                for i in range(NUM_STUDENTS):
                    writer.writerow(
                        [
                            i + 1,
                            self.name_entries[i].get(),
                            self.midterm_entries[i].get(),
                            self.final_entries[i].get(),
                            self.total_labels[i].cget("text"),
                            self.grade_labels[i].cget("text"),
                        ]
                    )
            messagebox.showinfo("สำเร็จ", f"บันทึกไฟล์เรียบร้อยแล้วที่:\n{file_path}")
        except Exception as e:
            messagebox.showerror("เกิดข้อผิดพลาด", str(e))


if __name__ == "__main__":
    root = tk.Tk()
    app = GradeApp(root)
    root.mainloop()

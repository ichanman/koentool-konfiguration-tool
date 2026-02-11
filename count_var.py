import pandas as pd
import tkinter as tk
from tkinter import filedialog, messagebox


# ----------------------------
# Configuration
# ----------------------------
class Config:
    WINDOW_TITLE = "KoenTool Konfiguration Tool"
    WINDOW_SIZE = "400x500"
    COLUMN_NAME = "Relasi 1"
    KEYWORD_CTRL = "CTRL"
    KEYWORD_IND = "IND"
    CSV_HEADER_ROW = 2


# ----------------------------
# Logic Layer (No GUI here)
# ----------------------------
class RelasiCounter:

    @staticmethod
    def count_from_csv(file_path):
        df = pd.read_csv(file_path, header=Config.CSV_HEADER_ROW)

        if Config.COLUMN_NAME not in df.columns:
            raise ValueError(f"Column '{Config.COLUMN_NAME}' not found.")

        relasi = df[Config.COLUMN_NAME]

        ctrl_count = relasi.astype(str).str.contains(
            Config.KEYWORD_CTRL, case=False, na=False).sum()

        ind_count = relasi.astype(str).str.contains(
            Config.KEYWORD_IND, case=False, na=False).sum()

        empty_count = relasi.isna().sum()

        return ctrl_count, ind_count, empty_count


# ----------------------------
# GUI Layer
# ----------------------------
class App:

    def __init__(self, root):
        self.root = root
        self.root.title(Config.WINDOW_TITLE)
        self.root.geometry(Config.WINDOW_SIZE)

        self.create_widgets()

    def create_widgets(self):
        tk.Label(
            self.root,
            text="Count CTRL / IND in Relasi 1",
            font=("Arial", 12, "bold")
        ).pack(pady=10)

        tk.Button(
            self.root,
            text="Pilih File CSV",
            command=self.select_file
        ).pack(pady=10)

        # Dynamic Banzai buttons
        for value in [10, 30, 50]:
            tk.Button(
                self.root,
                text=f"Banzai {value}",
                command=lambda v=value: self.banzai_popup(v)
            ).pack(pady=5)

    # ----------------------------
    # UI Handlers
    # ----------------------------

    def select_file(self):
        file_path = filedialog.askopenfilename(
            title=Config.WINDOW_TITLE,
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )

        if not file_path:
            messagebox.showinfo("Info", "File tidak dipilih.")
            return

        try:
            ctrl, ind, empty = RelasiCounter.count_from_csv(file_path)

            messagebox.showinfo(
                "Relasi Counts",
                f"CTRL: {ctrl}\n"
                f"IND: {ind}\n"
                f"Empty: {empty}"
            )

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def banzai_popup(self, padding):
        messagebox.showinfo("Banzai", f"Pady value is {padding}")


# ----------------------------
# Program Entry Point
# ----------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()

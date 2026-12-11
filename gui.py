"""Graphical Unit Converter built with Tkinter (Python standard library)."""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

from converter import celsius_to_fahrenheit, km_to_miles, kg_to_pounds

# Each entry stores its label, unit, and conversion function in both directions.
CONVERSIONS = {
    "Temperature": {
        "Celsius (°C) → Fahrenheit (°F)": ("°C", "°F", celsius_to_fahrenheit,
                                             lambda value: (value - 32) * 5 / 9),
        "Fahrenheit (°F) → Celsius (°C)": ("°F", "°C",
                                             lambda value: (value - 32) * 5 / 9,
                                             celsius_to_fahrenheit),
    },
    "Distance": {
        "Kilometres (km) → Miles (mi)": ("km", "mi", km_to_miles,
                                           lambda value: value / 0.621371),
        "Miles (mi) → Kilometres (km)": ("mi", "km",
                                           lambda value: value / 0.621371,
                                           km_to_miles),
    },
    "Weight": {
        "Kilograms (kg) → Pounds (lb)": ("kg", "lb", kg_to_pounds,
                                           lambda value: value / 2.20462),
        "Pounds (lb) → Kilograms (kg)": ("lb", "kg",
                                           lambda value: value / 2.20462,
                                           kg_to_pounds),
    },
}


class UnitConverterApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Unit Converter | Python Project")
        self.geometry("850x650")
        self.minsize(720, 560)
        self.configure(bg="#101827")
        self.history = []
        self._configure_styles()
        self._build_interface()
        self._update_conversion_choices()

    def _configure_styles(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TCombobox", padding=9, fieldbackground="#1f2b3d",
                        background="#26364c", foreground="#f3f6fb")
        style.map("TCombobox", fieldbackground=[("readonly", "#1f2b3d")],
                  foreground=[("readonly", "#f3f6fb")])
        style.configure("Treeview", background="#172235", foreground="#e7edf7",
                        fieldbackground="#172235", rowheight=28, borderwidth=0)
        style.configure("Treeview.Heading", background="#26364c",
                        foreground="#e7edf7", padding=8, relief="flat")
        style.map("Treeview", background=[("selected", "#315d91")])

    def _label(self, parent, text, size=11, color="#c5d0df", bold=False):
        return tk.Label(parent, text=text, bg=parent.cget("bg"), fg=color,
                        font=("Segoe UI", size, "bold" if bold else "normal"))

    def _build_interface(self):
        header = tk.Frame(self, bg="#101827")
        header.pack(fill="x", padx=36, pady=(28, 8))
        self._label(header, "UNIT CONVERTER", 23, "#f5f8ff", True).pack(anchor="w")
        self._label(header, "A clean, simple conversion workspace", 10, "#93a4bb").pack(anchor="w", pady=(4, 0))

        card = tk.Frame(self, bg="#1a2638", highlightbackground="#2b3b52",
                        highlightthickness=1)
        card.pack(fill="x", padx=36, pady=20)

        inner = tk.Frame(card, bg="#1a2638")
        inner.pack(fill="x", padx=26, pady=24)

        self._label(inner, "CONVERSION CATEGORY", 9, "#8fa4bf", True).pack(anchor="w")
        self.category_var = tk.StringVar(value="Temperature")
        self.category_box = ttk.Combobox(inner, textvariable=self.category_var,
                                         values=list(CONVERSIONS), state="readonly",
                                         font=("Segoe UI", 11))
        self.category_box.pack(fill="x", pady=(7, 18))
        self.category_box.bind("<<ComboboxSelected>>", self._update_conversion_choices)

        self._label(inner, "CONVERSION", 9, "#8fa4bf", True).pack(anchor="w")
        self.conversion_var = tk.StringVar()
        self.conversion_box = ttk.Combobox(inner, textvariable=self.conversion_var,
                                           state="readonly", font=("Segoe UI", 11))
        self.conversion_box.pack(fill="x", pady=(7, 18))
        self.conversion_box.bind("<<ComboboxSelected>>", self._update_unit_labels)

        input_row = tk.Frame(inner, bg="#1a2638")
        input_row.pack(fill="x")
        left = tk.Frame(input_row, bg="#1a2638")
        left.pack(side="left", fill="x", expand=True, padx=(0, 10))
        right = tk.Frame(input_row, bg="#1a2638")
        right.pack(side="left", fill="x", expand=True, padx=(10, 0))
        self._label(left, "VALUE TO CONVERT", 9, "#8fa4bf", True).pack(anchor="w")
        self.value_entry = tk.Entry(left, bg="#101827", fg="#f5f8ff",
                                    insertbackground="#ffffff", relief="flat",
                                    font=("Segoe UI", 16), highlightthickness=1,
                                    highlightbackground="#34465f",
                                    highlightcolor="#5c9ce6")
        self.value_entry.pack(fill="x", ipady=12, pady=(7, 0))
        self._label(right, "OUTPUT UNIT", 9, "#8fa4bf", True).pack(anchor="w")
        self.output_unit = tk.Label(right, text="°F", bg="#101827", fg="#f5f8ff",
                                    font=("Segoe UI", 16), anchor="w",
                                    padx=14, pady=12, highlightthickness=1,
                                    highlightbackground="#34465f")
        self.output_unit.pack(fill="x", pady=(7, 0))

        controls = tk.Frame(inner, bg="#1a2638")
        controls.pack(fill="x", pady=(20, 0))
        self.convert_button = tk.Button(controls, text="Convert",
                                        command=self.convert,
                                        bg="#3979c6", fg="white",
                                        activebackground="#4b8bd8",
                                        activeforeground="white",
                                        relief="flat", cursor="hand2",
                                        font=("Segoe UI", 11, "bold"),
                                        padx=22, pady=11)
        self.convert_button.pack(side="left")
        tk.Button(controls, text="Clear", command=self.clear,
                  bg="#2a3a50", fg="#e7edf7", activebackground="#354a65",
                  activeforeground="white", relief="flat", cursor="hand2",
                  font=("Segoe UI", 10), padx=18, pady=11).pack(side="left", padx=10)

        result_card = tk.Frame(self, bg="#142b35", highlightbackground="#24505b",
                               highlightthickness=1)
        result_card.pack(fill="x", padx=36, pady=(0, 18))
        result_inner = tk.Frame(result_card, bg="#142b35")
        result_inner.pack(fill="x", padx=24, pady=17)
        self._label(result_inner, "RESULT", 9, "#8ec7c2", True).pack(anchor="w")
        self.result_var = tk.StringVar(value="Your converted value will appear here.")
        tk.Label(result_inner, textvariable=self.result_var, bg="#142b35",
                 fg="#f1fffd", font=("Segoe UI", 20, "bold"),
                 anchor="w", justify="left").pack(fill="x", pady=(7, 0))

        history_header = tk.Frame(self, bg="#101827")
        history_header.pack(fill="x", padx=36, pady=(4, 8))
        self._label(history_header, "RECENT CONVERSIONS", 10, "#dce5f2", True).pack(side="left")
        tk.Button(history_header, text="Clear history", command=self.clear_history,
                  bg="#101827", fg="#8fa4bf", activebackground="#101827",
                  activeforeground="#ffffff", relief="flat", cursor="hand2",
                  font=("Segoe UI", 9)).pack(side="right")
        self.history_table = ttk.Treeview(self, columns=("time", "conversion", "result"),
                                          show="headings", height=5)
        self.history_table.heading("time", text="TIME")
        self.history_table.heading("conversion", text="CONVERSION")
        self.history_table.heading("result", text="RESULT")
        self.history_table.column("time", width=90, anchor="center")
        self.history_table.column("conversion", width=390)
        self.history_table.column("result", width=220)
        self.history_table.pack(fill="both", expand=True, padx=36, pady=(0, 22))

        self.value_entry.bind("<Return>", lambda _event: self.convert())
        self.value_entry.focus_set()

    def _update_conversion_choices(self, _event=None):
        choices = list(CONVERSIONS[self.category_var.get()])
        self.conversion_box["values"] = choices
        self.conversion_var.set(choices[0])
        self._update_unit_labels()

    def _update_unit_labels(self, _event=None):
        details = CONVERSIONS[self.category_var.get()][self.conversion_var.get()]
        self.output_unit.config(text=details[1])

    def convert(self):
        raw = self.value_entry.get().strip()
        if not raw:
            messagebox.showwarning("Input required", "Enter a value before converting.")
            self.value_entry.focus_set()
            return
        try:
            value = float(raw)
        except ValueError:
            messagebox.showerror("Invalid input", "Please enter a valid number, for example 12.5.")
            self.value_entry.focus_set()
            return

        label = self.conversion_var.get()
        source_unit, target_unit, function, _reverse = CONVERSIONS[self.category_var.get()][label]
        answer = function(value)
        result_text = f"{answer:,.2f} {target_unit}"
        self.result_var.set(f"{value:,.2f} {source_unit}  =  {result_text}")

        timestamp = datetime.now().strftime("%H:%M:%S")
        self.history.insert(0, (timestamp, label, result_text))
        self.history_table.insert("", 0, values=(timestamp, label, result_text))
        children = self.history_table.get_children()
        if len(children) > 30:
            self.history_table.delete(children[-1])

    def clear(self):
        self.value_entry.delete(0, tk.END)
        self.result_var.set("Your converted value will appear here.")
        self.value_entry.focus_set()

    def clear_history(self):
        for item in self.history_table.get_children():
            self.history_table.delete(item)
        self.history.clear()


if __name__ == "__main__":
    UnitConverterApp().mainloop()

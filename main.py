import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path

class TextEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("Matn yozish dasturi")
        self.root.geometry("900x600")
        self.current_file = None
        self.text = tk.Text(root, wrap="word", undo=True, font=("Segoe UI", 12))
        self.text.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        self._build_menu()
        self.status = tk.Label(root, text="Tayyor", anchor="w")
        self.status.pack(fill="x", padx=10, pady=(0, 6))
        self.text.bind("<<Modified>>", self._modified)

    def _build_menu(self):
        menu = tk.Menu(self.root)
        file_menu = tk.Menu(menu, tearoff=False)
        file_menu.add_command(label="Yangi", command=self.new_file, accelerator="Ctrl+N")
        file_menu.add_command(label="Ochish...", command=self.open_file, accelerator="Ctrl+O")
        file_menu.add_command(label="Saqlash", command=self.save_file, accelerator="Ctrl+S")
        file_menu.add_command(label="Boshqa nom bilan saqlash...", command=self.save_as)
        file_menu.add_separator()
        file_menu.add_command(label="Chiqish", command=self.root.destroy)
        menu.add_cascade(label="Fayl", menu=file_menu)
        edit_menu = tk.Menu(menu, tearoff=False)
        edit_menu.add_command(label="Bekor qilish", command=lambda: self.text.edit_undo())
        edit_menu.add_command(label="Qaytarish", command=lambda: self.text.edit_redo())
        edit_menu.add_separator()
        edit_menu.add_command(label="Hammasini belgilash", command=lambda: self.text.tag_add("sel", "1.0", "end-1c"))
        menu.add_cascade(label="Tahrirlash", menu=edit_menu)
        self.root.config(menu=menu)
        self.root.bind("<Control-n>", lambda e: self.new_file())
        self.root.bind("<Control-o>", lambda e: self.open_file())
        self.root.bind("<Control-s>", lambda e: self.save_file())

    def _modified(self, _event=None):
        if self.text.edit_modified():
            self.status.config(text="Tahrirlanmoqda...")
            self.text.edit_modified(False)

    def new_file(self):
        if self._confirm_discard():
            self.text.delete("1.0", "end")
            self.current_file = None
            self.root.title("Matn yozish dasturi — Yangi hujjat")

    def open_file(self):
        path = filedialog.askopenfilename(filetypes=[("Matn fayllari", "*.txt"), ("Barcha fayllar", "*.*")])
        if not path:
            return
        try:
            content = Path(path).read_text(encoding="utf-8")
            self.text.delete("1.0", "end")
            self.text.insert("1.0", content)
            self.current_file = Path(path)
            self.root.title(f"Matn yozish dasturi — {self.current_file.name}")
            self.status.config(text=f"Ochildi: {path}")
        except Exception as exc:
            messagebox.showerror("Xatolik", f"Faylni ochib bo‘lmadi:\n{exc}")

    def save_file(self):
        if self.current_file is None:
            return self.save_as()
        return self._write_file(self.current_file)

    def save_as(self):
        path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Matn fayllari", "*.txt"), ("Barcha fayllar", "*.*")])
        if not path:
            return False
        self.current_file = Path(path)
        return self._write_file(self.current_file)

    def _write_file(self, path):
        try:
            Path(path).write_text(self.text.get("1.0", "end-1c"), encoding="utf-8")
            self.root.title(f"Matn yozish dasturi — {Path(path).name}")
            self.status.config(text=f"Saqlandi: {path}")
            return True
        except Exception as exc:
            messagebox.showerror("Xatolik", f"Faylni saqlab bo‘lmadi:\n{exc}")
            return False

    def _confirm_discard(self):
        if not self.text.get("1.0", "end-1c").strip():
            return True
        return messagebox.askyesno("Tasdiqlash", "Matnni saqlamasdan davom etasizmi?")

if __name__ == "__main__":
    root = tk.Tk()
    TextEditor(root)
    root.mainloop()

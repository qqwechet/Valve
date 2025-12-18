import os
import tkinter as tk
from tkinter import messagebox

tile_count = 0
def next_tile():
    global tile_count
    x = 30 + (tile_count % 5) * 40
    y = 60 + (tile_count // 5) * 40
    tile_count += 1
    return f"+{x}+{y}"

# ===== winv 系统 =====
class WinV:
    def __init__(self, root):
        self.root = root
        self.root.title("winv nt0.99")
        self.root.geometry("640x400")
        self.root.configure(bg="black")
        self.root.resizable(False, False)
        self.is_chinese = False

        self.bind_keys()
        self.create_menu()
        self.create_desktop()
        self.program_manager()

    # ===== 快捷键 =====
    def bind_keys(self):
        self.root.bind_all("<Alt-f>", lambda e: self.program_manager())
        self.root.bind_all("<Alt-p>", lambda e: self.paint())
        self.root.bind_all("<Alt-d>", lambda e: self.dos_prompt())
        self.root.bind_all("<Alt-x>", lambda e: self.root.quit())

    # ===== 菜单 =====
    def create_menu(self):
        menu = tk.Menu(self.root, bg="black", fg="green")

        file_menu = tk.Menu(menu, tearoff=0, bg="black", fg="green")
        file_menu.add_command(label="Program Manager", command=self.program_manager)
        file_menu.add_command(label="File Manager", command=self.file_manager)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)

        help_menu = tk.Menu(menu, tearoff=0, bg="black", fg="green")
        help_menu.add_command(label="About", command=self.about)
        help_menu.add_command(label="Update Log", command=self.show_update_log)

        menu.add_cascade(label="File", menu=file_menu)
        menu.add_cascade(label="Help", menu=help_menu)
        self.root.config(menu=menu)

    # ===== 桌面 =====
    def create_desktop(self):
        self.label_title = tk.Label(
            self.root,
            text="winv nt0.99",
            bg="black",
            fg="green",
            font=("Courier", 14)
        )
        self.label_title.pack(pady=10)

        self.btn_zh = tk.Button(self.root, text="ZH-S / EN", width=20, command=self.toggle_language)
        self.btn_zh.pack(pady=5)

    def toggle_language(self):
        self.is_chinese = not self.is_chinese
        self.label_title.config(
            text="winv nt0.99 - 中文" if self.is_chinese else "winv nt0.99"
        )
        messagebox.showinfo(title="Info", message=f"语言切换为：{'中文' if self.is_chinese else 'English'}")

    # ===== Program Manager =====
    def program_manager(self):
        win = tk.Toplevel(self.root)
        win.title("Program Manager")
        win.geometry("280x200" + next_tile())
        win.resizable(False, False)

        tk.Label(win, text="Programs", fg="green", bg="black").pack(pady=5)
        tk.Button(win, text="MS-DOS Prompt", width=22, command=self.dos_prompt).pack(pady=5)
        tk.Button(win, text="Paint", width=22, command=self.paint).pack(pady=5)
        tk.Button(win, text="File Manager", width=22, command=self.file_manager).pack(pady=5)

    # ===== DOS Prompt =====
    def dos_prompt(self):
        win = tk.Toplevel(self.root)
        win.title("MS-DOS Prompt")
        win.geometry("400x200" + next_tile())
        win.configure(bg="black")

        text = tk.Text(win, bg="black", fg="green")
        text.pack(fill="both", expand=True)
        text.insert("end", "Microsoft MS-DOS\nC:\\>")

    # ===== Paint =====
    def paint(self):
        win = tk.Toplevel(self.root)
        win.title("Paint")
        win.geometry("260x260" + next_tile())
        win.resizable(False, False)

        canvas = tk.Canvas(win, bg="white", width=240, height=240)
        canvas.pack(padx=10, pady=10)

        def draw(e):
            x = e.x // 8 * 8
            y = e.y // 8 * 8
            canvas.create_rectangle(x, y, x+8, y+8, fill="black", outline="black")

        canvas.bind("<Button-1>", draw)

    # ===== File Manager =====
    def file_manager(self):
        win = tk.Toplevel(self.root)
        win.title("File Manager")
        win.geometry("400x260" + next_tile())
        win.resizable(False, False)

        path = tk.StringVar(value=os.getcwd())
        tk.Label(win, textvariable=path, fg="green", bg="black").pack(anchor="w")

        box = tk.Listbox(win, bg="black", fg="green")
        box.pack(fill="both", expand=True)

        def refresh():
            box.delete(0, "end")
            box.insert("end", "..")
            for f in os.listdir(path.get()):
                box.insert("end", f)

        def open_item(e):
            sel = box.get(box.curselection())
            new = os.path.join(path.get(), sel)
            if sel == "..":
                path.set(os.path.dirname(path.get()))
                refresh()
            elif os.path.isdir(new):
                path.set(new)
                refresh()
            else:
                self.open_file(new)

        box.bind("<Double-Button-1>", open_item)
        refresh()

    def open_file(self, filepath):
        win = tk.Toplevel(self.root)
        win.title(os.path.basename(filepath))
        win.geometry("400x300" + next_tile())

        text = tk.Text(win, bg="black", fg="green")
        text.pack(fill="both", expand=True)

        try:
            with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
                text.insert("end", f.read())
        except:
            text.insert("end", "Cannot open file.")

    # ===== About =====
    def about(self):
        messagebox.showinfo(title="About winv nt0.99", message="winv nt0.99\nWindows 1 style simulation\nPython3 + Tkinter\nFully stable")

    # ===== Update Log =====
    def show_update_log(self):
        update_file = "update.txt"
        if os.path.exists(update_file):
            with open(update_file, "r", encoding="utf-8") as f:
                content = f.read()
        else:
            content = "No update log found."
        messagebox.showinfo(title="Update Log", message=content)

# ===== 启动画面（ASCII Logo）=====
def boot_screen(root, callback):
    boot = tk.Frame(root, bg="black")
    boot.place(relwidth=1, relheight=1)

    logo = tk.Label(
        boot,
        text="""
██ ██ ██ ███ ██ ██ ██
██ ██ ██ ████ ██ ██ ██
██ █ ██ ██ ██ ██ ██ ██ ██
██ ███ ██ ██ ██ ██ ██ ██ ██
 ███ ███ ██ ██ ████ ████

        winv nt0.99
""",
        bg="black", fg="green", font=("Courier", 10), justify="center"
    )
    logo.pack(expand=True)

    root.after(2000, lambda: (boot.destroy(), callback()))

# ===== 主入口 =====
if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("640x400")
    root.resizable(False, False)
    boot_screen(root, lambda: WinV(root))
    root.mainloop()

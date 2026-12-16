from pathlib import Path
from math import ceil
import sys

TITLE = 'ЛР6 — Ферромагнитный резонанс'
FOLDER = 'Результаты'
FIRST = '01_поглощение.png'

def show_window(files):
    import tkinter as tk

    window = tk.Tk()
    window.title(TITLE)
    index = 0
    image_label = tk.Label(window)
    image_label.pack(padx=10, pady=8)
    caption = tk.Label(window)
    caption.pack(pady=5)
    buttons = tk.Frame(window)
    buttons.pack(pady=10)

    def show(step=0):
        nonlocal index
        index = (index + step) % len(files)
        image = tk.PhotoImage(file=str(files[index]))
        scale = max(1, ceil(image.width() / (window.winfo_screenwidth() - 90)),
                    ceil(image.height() / (window.winfo_screenheight() - 200)))
        image = image.subsample(scale) if scale > 1 else image
        image_label.config(image=image)
        image_label.image = image
        caption.config(text=f"{index + 1} из {len(files)}")

    tk.Button(buttons, text="Назад", command=lambda: show(-1)).pack(side="left", padx=8)
    tk.Button(buttons, text="Вперёд", command=lambda: show(1)).pack(side="left", padx=8)
    window.bind("<Left>", lambda event: show(-1))
    window.bind("<Right>", lambda event: show(1))
    show()
    window.mainloop()

def show_in_browser(files):
    from html import escape
    from tempfile import NamedTemporaryFile
    import webbrowser

    with NamedTemporaryFile(mode="w", encoding="utf-8", suffix=".html", delete=False) as page:
        page.write(f'<!doctype html><meta charset="utf-8"><title>{escape(TITLE)}</title>')
        page.write(f'<h1>{escape(TITLE)}</h1>')
        for file in files:
            label = escape(file.stem.replace("_", " "))
            page.write(f'<figure><img src="{file.as_uri()}" alt="{label}" style="max-width:100%"><figcaption>{label}</figcaption></figure>')
    webbrowser.open(Path(page.name).as_uri())

def main():
    directory = Path(__file__).resolve().with_name(FOLDER)
    files = sorted(directory.glob("*.png"), key=lambda file: (file.name != FIRST, file.name))
    print(TITLE, flush=True)
    if not files:
        message = "Графики не найдены. Распакуй весь архив и запусти файл из папки."
        if sys.platform == "win32":
            from ctypes import windll
            windll.user32.MessageBoxW(None, message, TITLE, 0x10)
        else:
            print(message)
        return
    print(f"Готовых графиков: {len(files)}", flush=True)
    print("Открываю графики.", flush=True)
    try:
        import tkinter as tk
    except ImportError:
        show_in_browser(files)
    else:
        try:
            show_window(files)
        except tk.TclError:
            show_in_browser(files)

if __name__ == "__main__":
    main()

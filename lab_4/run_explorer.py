import ctypes
from pathlib import Path
import sys
import tkinter as tk
from tkinter import messagebox
import webbrowser


LAB_2 = Path(__file__).resolve().parents[1] / 'lab_2'
sys.path.insert(0, str(LAB_2))
from menu_explorer import Explorer, core


HELP_PATH = Path(__file__).with_name('help.html').resolve()


class ExplorerWithHelp(Explorer):
    def show_help(self):
        if HELP_PATH.is_file() and webbrowser.open(HELP_PATH.as_uri()):
            return
        messagebox.showerror(
            'Справка',
            f'Не удалось открыть справку. Проверьте наличие файла и откройте его в браузере.\n\n{HELP_PATH}',
            parent=self.root,
        )


def main():
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except (AttributeError, OSError):
        pass

    target = sys.argv[1] if len(sys.argv) > 1 else str(Path.cwd())
    try:
        directory = core.resolve_directory(str(Path.cwd()), target)
    except ValueError as error:
        raise SystemExit(str(error)) from None

    root = tk.Tk()
    ExplorerWithHelp(root, directory)
    root.mainloop()


if __name__ == '__main__':
    main()

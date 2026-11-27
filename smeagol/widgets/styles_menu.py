import tkinter as tk
import re

class StylesMenu(tk.Menu):
    def __init__(self, parent, tearoff):
        self.submenus = {}
        super().__init__(parent, tearoff=tearoff)

    def add_style(self, style, variable, command):
        name = re.sub(r'[<>/]', '', style.close)
        submenu = self.submenus.get(name, None)
        if not submenu:
            submenu = tk.Menu(self.master)
            self.add_cascade(menu=submenu, label=name)
            self.submenus[name] = submenu
        key = ('ctrl+' + style.key if style.key else '').replace('KeyPress-', ''
                                                                 ).replace('Alt-', 'alt+')
        submenu.add_checkbutton(label=style.name + 10 * ' ' + key,
                                variable=variable,
                                command=command)

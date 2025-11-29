#!/usr/bin/env python3
"""
Главный файл приложения для добавления водяных знаков
"""

import tkinter as tk
from gui import WatermarkApp

def main():
    """Точка входа в приложение"""
    root = tk.Tk()
    app = WatermarkApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
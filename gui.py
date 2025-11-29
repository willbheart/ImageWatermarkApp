"""
Модуль графического интерфейса
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, colorchooser
from PIL import Image, ImageTk
import os

from image_processor import ImageProcessor


class WatermarkApp:
    """Главный класс приложения с графическим интерфейсом"""

    def __init__(self, root):
        self.root = root
        self.root.title("Watermark Application")
        self.root.geometry("800x600")
        self.root.minsize(700, 500)

        # Инициализация компонентов
        self.image_processor = ImageProcessor()
        self.current_image_path = None
        self.watermark_image_path = None
        self.preview_image = None

        self.setup_ui()
        self.setup_bindings()

    def setup_ui(self):
        """Создание пользовательского интерфейса"""
        self.setup_main_frame()
        self.setup_image_selection()
        self.setup_watermark_type_selection()
        self.setup_text_watermark_options()
        self.setup_image_watermark_options()
        self.setup_common_options()
        self.setup_action_buttons()
        self.setup_preview_area()
        self.setup_status_bar()

        # Изначально скрываем опции для изображений
        self.toggle_watermark_type()

    def setup_main_frame(self):
        """Настройка главного фрейма"""
        self.main_frame = ttk.Frame(self.root, padding="10")
        self.main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Настройка весов сетки
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        self.main_frame.columnconfigure(1, weight=1)

    def setup_image_selection(self):
        """Настройка выбора изображения"""
        # Заголовок
        title_label = ttk.Label(self.main_frame, text="Watermark Application",
                                font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 15))

        # Выбор изображения
        ttk.Label(self.main_frame, text="Select Image:").grid(
            row=1, column=0, sticky=tk.W, pady=5
        )

        self.image_path_var = tk.StringVar()
        image_entry = ttk.Entry(
            self.main_frame,
            textvariable=self.image_path_var,
            state='readonly'
        )
        image_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5)

        ttk.Button(
            self.main_frame,
            text="Browse",
            command=self.browse_image
        ).grid(row=1, column=2, padx=5)

    def setup_watermark_type_selection(self):
        """Настройка выбора типа водяного знака"""
        ttk.Label(self.main_frame, text="Watermark Type:").grid(
            row=2, column=0, sticky=tk.W, pady=5
        )

        self.watermark_type = tk.StringVar(value="text")
        type_frame = ttk.Frame(self.main_frame)
        type_frame.grid(row=2, column=1, columnspan=2, sticky=tk.W, pady=5)

        ttk.Radiobutton(
            type_frame,
            text="Text Watermark",
            variable=self.watermark_type,
            value="text",
            command=self.toggle_watermark_type
        ).pack(side=tk.LEFT, padx=(0, 20))

        ttk.Radiobutton(
            type_frame,
            text="Image Watermark",
            variable=self.watermark_type,
            value="image",
            command=self.toggle_watermark_type
        ).pack(side=tk.LEFT)

    def setup_text_watermark_options(self):
        """Настройка опций для текстового водяного знака"""
        self.text_frame = ttk.LabelFrame(
            self.main_frame,
            text="Text Watermark Settings",
            padding="10"
        )
        self.text_frame.grid(
            row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5
        )

        # Текст водяного знака
        ttk.Label(self.text_frame, text="Watermark Text:").grid(
            row=0, column=0, sticky=tk.W
        )
        self.text_var = tk.StringVar(value="Your Watermark")
        ttk.Entry(self.text_frame, textvariable=self.text_var).grid(
            row=0, column=1, sticky=(tk.W, tk.E), padx=5, pady=2
        )

        # Размер шрифта
        ttk.Label(self.text_frame, text="Font Size:").grid(
            row=1, column=0, sticky=tk.W
        )
        self.font_size_var = tk.IntVar(value=36)
        ttk.Spinbox(
            self.text_frame,
            from_=10, to=100,
            textvariable=self.font_size_var,
            width=10
        ).grid(row=1, column=1, sticky=tk.W, padx=5, pady=2)

        # Цвет текста
        ttk.Label(self.text_frame, text="Text Color:").grid(
            row=2, column=0, sticky=tk.W
        )
        self.color_var = tk.StringVar(value="#FFFFFF")
        color_frame = ttk.Frame(self.text_frame)
        color_frame.grid(row=2, column=1, sticky=tk.W, padx=5, pady=2)

        ttk.Entry(color_frame, textvariable=self.color_var, width=10).grid(
            row=0, column=0
        )
        ttk.Button(
            color_frame,
            text="Choose Color",
            command=self.choose_color
        ).grid(row=0, column=1, padx=5)

        # Настройка сетки для текстового фрейма
        self.text_frame.columnconfigure(1, weight=1)

    def setup_image_watermark_options(self):
        """Настройка опций для графического водяного знака"""
        self.image_frame = ttk.LabelFrame(
            self.main_frame,
            text="Image Watermark Settings",
            padding="10"
        )
        self.image_frame.grid(
            row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5
        )

        # Выбор изображения водяного знака
        ttk.Label(self.image_frame, text="Watermark Image:").grid(
            row=0, column=0, sticky=tk.W
        )
        self.watermark_path_var = tk.StringVar()
        ttk.Entry(
            self.image_frame,
            textvariable=self.watermark_path_var,
            state='readonly'
        ).grid(row=0, column=1, sticky=(tk.W, tk.E), padx=5, pady=2)

        ttk.Button(
            self.image_frame,
            text="Browse",
            command=self.browse_watermark_image
        ).grid(row=0, column=2, padx=5)

        # Прозрачность
        ttk.Label(self.image_frame, text="Opacity:").grid(
            row=1, column=0, sticky=tk.W
        )
        self.opacity_var = tk.IntVar(value=128)
        opacity_frame = ttk.Frame(self.image_frame)
        opacity_frame.grid(row=1, column=1, columnspan=2, sticky=(tk.W, tk.E), pady=2)

        ttk.Scale(
            opacity_frame,
            from_=0, to=255,
            variable=self.opacity_var,
            orient=tk.HORIZONTAL
        ).pack(side=tk.LEFT, fill=tk.X, expand=True)

        ttk.Label(
            opacity_frame,
            textvariable=self.opacity_var,
            width=3
        ).pack(side=tk.RIGHT, padx=5)

        # Настройка сетки для графического фрейма
        self.image_frame.columnconfigure(1, weight=1)

    def setup_common_options(self):
        """Настройка общих опций"""
        common_frame = ttk.LabelFrame(
            self.main_frame,
            text="Watermark Position",
            padding="10"
        )
        common_frame.grid(
            row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5
        )

        self.position_var = tk.StringVar(value="bottom-right")
        positions = [
            ("Top Left", "top-left"),
            ("Top Right", "top-right"),
            ("Bottom Left", "bottom-left"),
            ("Bottom Right", "bottom-right"),
            ("Center", "center")
        ]

        for i, (text, value) in enumerate(positions):
            ttk.Radiobutton(
                common_frame,
                text=text,
                variable=self.position_var,
                value=value
            ).grid(row=0, column=i, padx=10, pady=5)

    def setup_action_buttons(self):
        """Настройка кнопок действий"""
        button_frame = ttk.Frame(self.main_frame)
        button_frame.grid(row=6, column=0, columnspan=3, pady=15)

        ttk.Button(
            button_frame,
            text="Preview Watermark",
            command=self.preview_watermark,
            style="Accent.TButton"
        ).pack(side=tk.LEFT, padx=10)

        ttk.Button(
            button_frame,
            text="Save Watermarked Image",
            command=self.save_watermarked_image
        ).pack(side=tk.LEFT, padx=10)

        # Стиль для акцентной кнопки
        style = ttk.Style()
        style.configure("Accent.TButton", foreground="white", background="#007acc")

    def setup_preview_area(self):
        """Настройка области предпросмотра"""
        preview_frame = ttk.LabelFrame(
            self.main_frame,
            text="Preview",
            padding="10"
        )
        preview_frame.grid(
            row=7, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5
        )
        preview_frame.columnconfigure(0, weight=1)
        preview_frame.rowconfigure(0, weight=1)

        self.preview_label = ttk.Label(
            preview_frame,
            text="No image selected\n\nSelect an image to see preview",
            anchor=tk.CENTER,
            background="white"
        )
        self.preview_label.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Настройка весов для области предпросмотра
        self.main_frame.rowconfigure(7, weight=1)

    def setup_status_bar(self):
        """Настройка строки состояния"""
        self.status_var = tk.StringVar(value="Ready to add watermarks")
        status_bar = ttk.Label(
            self.main_frame,
            textvariable=self.status_var,
            relief=tk.SUNKEN,
            padding="5 2"
        )
        status_bar.grid(row=8, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(5, 0))

    def setup_bindings(self):
        """Настройка привязок событий"""
        self.root.bind('<Control-o>', lambda e: self.browse_image())
        self.root.bind('<Control-s>', lambda e: self.save_watermarked_image())
        self.root.bind('<Control-p>', lambda e: self.preview_watermark())

    def toggle_watermark_type(self):
        """Переключение между типами водяных знаков"""
        if self.watermark_type.get() == "text":
            self.text_frame.grid()
            self.image_frame.grid_remove()
        else:
            self.text_frame.grid_remove()
            self.image_frame.grid()

    def browse_image(self):
        """Выбор основного изображения"""
        file_path = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[
                ("Image files", "*.jpg *.jpeg *.png *.bmp *.gif"),
                ("All files", "*.*")
            ]
        )
        if file_path and self.image_processor.validate_image_file(file_path):
            self.current_image_path = file_path
            self.image_path_var.set(file_path)
            self.update_preview()
            self.status_var.set(f"Loaded: {os.path.basename(file_path)}")
        elif file_path:
            messagebox.showerror("Error", "Unsupported image format")

    def browse_watermark_image(self):
        """Выбор изображения для водяного знака"""
        file_path = filedialog.askopenfilename(
            title="Select Watermark Image",
            filetypes=[
                ("PNG files", "*.png"),
                ("JPEG files", "*.jpg *.jpeg"),
                ("All files", "*.*")
            ]
        )
        if file_path and self.image_processor.validate_image_file(file_path):
            self.watermark_image_path = file_path
            self.watermark_path_var.set(file_path)
            self.status_var.set(f"Watermark image loaded: {os.path.basename(file_path)}")
        elif file_path:
            messagebox.showerror("Error", "Unsupported image format")

    def choose_color(self):
        """Выбор цвета текста"""
        color = colorchooser.askcolor(initialcolor=self.color_var.get())
        if color[1]:
            self.color_var.set(color[1])

    def get_watermark_data(self):
        """Получение данных о водяном знаке"""
        if self.watermark_type.get() == "text":
            return {
                'type': 'text',
                'text': self.text_var.get(),
                'font_size': self.font_size_var.get(),
                'color': self.color_var.get(),
                'position': self.position_var.get(),
                'font': 'arial.ttf',
                'stroke': True
            }
        else:
            if not self.watermark_image_path:
                raise ValueError("Please select a watermark image")

            watermark_image = Image.open(self.watermark_image_path)
            return {
                'type': 'image',
                'image': watermark_image,
                'opacity': self.opacity_var.get(),
                'position': self.position_var.get()
            }

    def preview_watermark(self):
        """Предпросмотр водяного знака"""
        if not self.current_image_path:
            messagebox.showwarning("Warning", "Please select an image first")
            return

        try:
            watermark_data = self.get_watermark_data()
            output_path, error = self.image_processor.add_watermark(
                self.current_image_path,
                watermark_data,
                "preview_temp.jpg"
            )

            if error:
                messagebox.showerror("Error", f"Failed to apply watermark: {error}")
                self.status_var.set("Error applying watermark")
                return

            self.update_preview(output_path)
            self.status_var.set("Preview generated successfully")

        except Exception as e:
            messagebox.showerror("Error", str(e))
            self.status_var.set("Error: " + str(e))

    def save_watermarked_image(self):
        """Сохранение изображения с водяным знаком"""
        if not self.current_image_path:
            messagebox.showwarning("Warning", "Please select an image first")
            return

        output_path = filedialog.asksaveasfilename(
            title="Save Watermarked Image",
            defaultextension=".jpg",
            filetypes=[
                ("JPEG files", "*.jpg"),
                ("PNG files", "*.png"),
                ("All files", "*.*")
            ]
        )

        if output_path:
            try:
                watermark_data = self.get_watermark_data()
                final_path, error = self.image_processor.add_watermark(
                    self.current_image_path,
                    watermark_data,
                    output_path
                )

                if error:
                    messagebox.showerror("Error", f"Failed to save image: {error}")
                    self.status_var.set("Error saving image")
                else:
                    messagebox.showinfo(
                        "Success",
                        f"Image saved successfully to:\n{final_path}"
                    )
                    self.status_var.set(f"Image saved: {os.path.basename(final_path)}")

            except Exception as e:
                messagebox.showerror("Error", str(e))
                self.status_var.set("Error: " + str(e))

    def update_preview(self, image_path=None):
        """Обновление превью изображения"""
        if image_path is None:
            image_path = self.current_image_path

        if image_path and os.path.exists(image_path):
            try:
                # Загружаем и масштабируем изображение для превью
                image = Image.open(image_path)

                # Масштабируем для превью
                preview_size = (400, 400)
                image.thumbnail(preview_size, Image.Resampling.LANCZOS)

                # Конвертируем для Tkinter
                self.preview_image = ImageTk.PhotoImage(image)
                self.preview_label.configure(image=self.preview_image)

            except Exception as e:
                self.preview_label.configure(
                    text=f"Error loading preview: {str(e)}",
                    image=''
                )
        else:
            self.preview_label.configure(
                text="No image selected\n\nSelect an image to see preview",
                image=''
            )
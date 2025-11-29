"""
Модуль со стратегиями для наложения водяных знаков
"""

from abc import ABC, abstractmethod
from PIL import Image, ImageDraw, ImageFont


class WatermarkStrategy(ABC):
    """Абстрактный класс для стратегий наложения водяных знаков"""

    @abstractmethod
    def apply_watermark(self, image, watermark_data):
        """Применяет водяной знак к изображению"""
        pass

    def _calculate_position(self, image_size, watermark_size, position):
        """Вычисляет позицию водяного знака"""
        img_width, img_height = image_size
        wm_width, wm_height = watermark_size

        padding = 20

        position_map = {
            "top-left": (padding, padding),
            "top-right": (img_width - wm_width - padding, padding),
            "bottom-left": (padding, img_height - wm_height - padding),
            "bottom-right": (img_width - wm_width - padding, img_height - wm_height - padding),
            "center": ((img_width - wm_width) // 2, (img_height - wm_height) // 2)
        }

        return position_map.get(position, (padding, padding))


class TextWatermarkStrategy(WatermarkStrategy):
    """Стратегия для текстовых водяных знаков"""

    def apply_watermark(self, image, watermark_data):
        draw = ImageDraw.Draw(image)

        # Загрузка шрифта
        font = self._load_font(
            watermark_data.get('font', 'arial.ttf'),
            watermark_data['font_size']
        )

        # Получаем размеры текста
        text_width, text_height = self._get_text_size(
            draw,
            watermark_data['text'],
            font
        )

        # Вычисляем позицию
        position = self._calculate_position(
            image.size,
            (text_width, text_height),
            watermark_data['position']
        )

        # Добавляем обводку для лучшей читаемости
        if watermark_data.get('stroke', True):
            self._add_text_stroke(
                draw,
                watermark_data['text'],
                font,
                position
            )

        # Добавляем основной текст
        draw.text(
            position,
            watermark_data['text'],
            font=font,
            fill=watermark_data['color']
        )

        return image

    def _load_font(self, font_name, font_size):
        """Загружает шрифт с обработкой ошибок"""
        try:
            return ImageFont.truetype(font_name, font_size)
        except:
            try:
                # Попробуем стандартные шрифты
                return ImageFont.truetype("arial.ttf", font_size)
            except:
                # Используем шрифт по умолчанию
                return ImageFont.load_default()

    def _get_text_size(self, draw, text, font):
        """Получает размеры текста"""
        bbox = draw.textbbox((0, 0), text, font=font)
        return bbox[2] - bbox[0], bbox[3] - bbox[1]

    def _add_text_stroke(self, draw, text, font, position):
        """Добавляет обводку вокруг текста"""
        stroke_width = 1
        for dx in [-stroke_width, 0, stroke_width]:
            for dy in [-stroke_width, 0, stroke_width]:
                if dx == 0 and dy == 0:
                    continue
                draw.text(
                    (position[0] + dx, position[1] + dy),
                    text,
                    font=font,
                    fill=(0, 0, 0)  # Черная обводка
                )


class ImageWatermarkStrategy(WatermarkStrategy):
    """Стратегия для водяных знаков в виде изображений"""

    def apply_watermark(self, image, watermark_data):
        watermark_img = watermark_data['image']
        opacity = watermark_data.get('opacity', 128)

        # Подготавливаем водяной знак
        watermark_img = self._prepare_watermark_image(
            watermark_img,
            image.size,
            opacity
        )

        # Вычисляем позицию
        position = self._calculate_position(
            image.size,
            watermark_img.size,
            watermark_data['position']
        )

        # Накладываем водяной знак
        image.paste(watermark_img, position, watermark_img)

        return image

    def _prepare_watermark_image(self, watermark_img, base_image_size, opacity):
        """Подготавливает изображение водяного знака"""
        # Изменяем размер водяного знака
        max_size = min(base_image_size) // 4  # Максимальный размер - 25% от меньшей стороны
        watermark_img.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)

        # Добавляем прозрачность
        if watermark_img.mode != 'RGBA':
            watermark_img = watermark_img.convert('RGBA')

        # Устанавливаем прозрачность
        alpha = watermark_img.split()[3]
        alpha = alpha.point(lambda p: p * opacity // 255)
        watermark_img.putalpha(alpha)

        return watermark_img
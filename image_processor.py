"""
Модуль для обработки изображений
"""

from PIL import Image
from watermark_strategies import TextWatermarkStrategy, ImageWatermarkStrategy


class ImageProcessor:
    """Класс для обработки изображений и добавления водяных знаков"""

    def __init__(self):
        self.strategies = {
            'text': TextWatermarkStrategy(),
            'image': ImageWatermarkStrategy()
        }

    def add_watermark(self, image_path, watermark_data, output_path=None):
        """
        Добавляет водяной знак к изображению

        Args:
            image_path: Путь к исходному изображению
            watermark_data: Данные водяного знака
            output_path: Путь для сохранения (опционально)

        Returns:
            tuple: (путь к сохраненному файлу, ошибка)
        """
        try:
            # Открываем и проверяем изображение
            image = self._open_and_validate_image(image_path)

            # Применяем водяной знак
            result_image = self._apply_watermark_strategy(image, watermark_data)

            # Сохраняем результат
            final_path = self._save_result_image(result_image, image_path, output_path)

            return final_path, None

        except Exception as e:
            return None, str(e)

    def _open_and_validate_image(self, image_path):
        """Открывает и проверяет изображение"""
        try:
            image = Image.open(image_path)
            return image.convert('RGBA')
        except Exception as e:
            raise Exception(f"Не удалось открыть изображение: {str(e)}")

    def _apply_watermark_strategy(self, image, watermark_data):
        """Применяет соответствующую стратегию водяного знака"""
        watermark_type = watermark_data['type']

        if watermark_type not in self.strategies:
            raise ValueError(f"Неизвестный тип водяного знака: {watermark_type}")

        strategy = self.strategies[watermark_type]
        return strategy.apply_watermark(image, watermark_data)

    def _save_result_image(self, image, original_path, output_path=None):
        """Сохраняет результат с водяным знаком"""
        # Конвертируем обратно в RGB если нужно
        if image.mode == 'RGBA':
            image = image.convert('RGB')

        # Генерируем путь для сохранения
        if output_path is None:
            output_path = self._generate_output_path(original_path)

        # Сохраняем с максимальным качеством
        image.save(output_path, quality=95)
        return output_path

    def _generate_output_path(self, original_path):
        """Генерирует путь для сохранения результата"""
        from pathlib import Path

        path = Path(original_path)
        return str(path.parent / f"{path.stem}_watermarked{path.suffix}")

    def get_supported_formats(self):
        """Возвращает список поддерживаемых форматов изображений"""
        return [".jpg", ".jpeg", ".png", ".bmp", ".gif"]

    def validate_image_file(self, file_path):
        """Проверяет, является ли файл поддерживаемым изображением"""
        from pathlib import Path

        path = Path(file_path)
        return path.suffix.lower() in self.get_supported_formats()
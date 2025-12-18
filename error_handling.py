"""
Обработка ошибок для утилит безопасности
"""

def handle_file_error(func):
    """Декоратор для обработки ошибок файлов"""
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except FileNotFoundError as e:
            return f"Ошибка: файл не найден - {e}"
        except PermissionError as e:
            return f"Ошибка: нет доступа - {e}"
        except Exception as e:
            return f"Неизвестная ошибка: {e}"
    return wrapper

#вспомогательно
import random
import string
import hashlib
import time

def generate_password(length=12, use_digits=True, use_special=True):
    if length < 8 or length > 64:
        raise ValueError("Длина пароля должна быть от 8 до 64 символов")
        # Базовый набор символов - буквы

    breakpoint()

    chars = string.ascii_letters
    # Цифры
    if use_digits:
        chars += string.digits

    # спец символы
    if use_special:
        chars += "!@#$%^&*()_+-=[]{}|;:,.<>?"

    breakpoint()

    password_chars = []
    if use_digits:
        password_chars.append(random.choice(string.digits))
    if use_special:
        password_chars.append(random.choice("!@#$%^&*()_+-=[]{}|;:,.<>?"))
    # Добираем
    remaining_length = length - len(password_chars)
    password_chars.extend(random.choice(chars) for _ in range(remaining_length))

    breakpoint()

    # рандомайзер
    random.shuffle(password_chars)

    # сборка
    password = ''.join(password_chars)
    return password

#вычисление хэша
def calculate_file_hash(file_path, algorithm='sha256'):
    try:
        hash_func = hashlib.new(algorithm)

        with open(file_path, 'rb') as f:
#блок
            for chunk in iter(lambda: f.read(4096), b''):
                hash_func.update(chunk)
        return hash_func.hexdigest()
    except FileNotFoundError:
        raise FileNotFoundError(f"Файл '{file_path}' не найден")
    except PermissionError:
        raise PermissionError(f"Нет доступа к файлу '{file_path}'")
    except Exception as e:
        raise Exception(f"Ошибка при чтении файла: {e}")

#analyse
def analyze_logs(file_path, keywords=None):
    if keywords is None:
        keywords = ['error', 'failed', 'unauthorized']
    suspicious_lines = []
    try:
        #UTF-8
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            for line_num, line in enumerate(f, 1):
                line_lower = line.lower().strip()

                # Проверка
                for keyword in keywords:
                    if keyword in line_lower:
                        suspicious_lines.append(f"[Строка {line_num}] {line.strip()}")
                        break

        return suspicious_lines

    except FileNotFoundError:
        raise FileNotFoundError(f"Файл '{file_path}' не найден")
    except PermissionError:
        raise PermissionError(f"Нет доступа к файлу '{file_path}'")
    except UnicodeDecodeError:
        #другие кодировки
        encodings = ['cp1251', 'cp866', 'iso-8859-1', 'windows-1252']

        for encoding in encodings:
            try:
                suspicious_lines = []
                with open(file_path, 'r', encoding=encoding, errors='ignore') as f:
                    for line_num, line in enumerate(f, 1):
                        line_lower = line.lower().strip()
                        for keyword in keywords:
                            if keyword in line_lower:
                                suspicious_lines.append(f"[Строка {line_num}] {line.strip()}")
                                break
                return suspicious_lines
            except:
                continue

        raise Exception("Не удалось прочитать файл. Попробуйте другую кодировку.")
    except Exception as e:
        raise Exception(f"Ошибка при чтении файла: {e}")

#URL
def check_url_availability(url):
    try:
        import requests
        from requests.exceptions import RequestException
    except ImportError:
        raise ImportError("Библиотека requests не установлена")

    try:
        # Устанавливаем заголовки
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7',
        }

        start_time = time.time()
        response = requests.get(
            url,
            headers=headers,
            timeout=10,
            allow_redirects=True,
            verify=True  # Проверка SSL сертификата
        )
        response_time = time.time() - start_time

        return response.status_code, response_time

    except requests.exceptions.Timeout:
        raise Exception(f"Таймаут при подключении к {url}")
    except requests.exceptions.ConnectionError:
        raise Exception(f"Ошибка подключения к {url}")
    except requests.exceptions.TooManyRedirects:
        raise Exception(f"Слишком много перенаправлений для {url}")
    except requests.exceptions.RequestException as e:
        raise Exception(f"Ошибка при проверке URL: {e}")
    except Exception as e:
        raise Exception(f"Неожиданная ошибка: {e}")

#шифр расшифир
def encrypt_decrypt_string(text, password, mode='encrypt'):
    try:
        from cryptography.fernet import Fernet
        from cryptography.hazmat.primitives import hashes
        from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        import base64
    except ImportError:
        raise ImportError("Библиотека cryptography не установлена")

    #ключ пароль
    password_bytes = password.encode('utf-8')
#cоль
    salt = b'security_salt_utils_v1'

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
    )

    key = base64.urlsafe_b64encode(kdf.derive(password_bytes))
    fernet = Fernet(key)

    if mode == 'encrypt':
        text_bytes = text.encode('utf-8')
        encrypted = fernet.encrypt(text_bytes)
        return base64.urlsafe_b64encode(encrypted).decode('utf-8')

    elif mode == 'decrypt':
        # Декодируем
        encrypted_bytes = base64.urlsafe_b64decode(text.encode('utf-8'))
        decrypted = fernet.decrypt(encrypted_bytes)
        return decrypted.decode('utf-8')

    else:
        raise ValueError("Неверный режим. Используйте 'encrypt' или 'decrypt'")
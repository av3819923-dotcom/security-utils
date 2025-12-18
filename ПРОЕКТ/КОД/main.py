import os
import sys
from utils import (
    generate_password,
    calculate_file_hash,
    analyze_logs,
    check_url_availability,
    encrypt_decrypt_string
)


# Очистка консоли
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


# Заголовок
def print_header():
    print('=' * 60)
    print('НАБОР УТИЛИТ БЕЗОПАСНОСТИ')
    print('=' * 60)


# Меню программы
def print_menu():
    print('\n' + '=' * 60)
    print('ГЛАВНОЕ МЕНЮ')
    print('=' * 60)
    print('1. Генератор паролей')
    print('2. Проверка хеша файла (SHA-256)')
    print('3. Анализ логов на подозрительные строки')
    print('4. Проверка доступности URL')
    print('5. Шифрование/расшифрование строки')
    print('0. Выход')
    print('-' * 60)


# Обработка выбора пользователя
def get_user_choice():
    try:
        choice = input("\nВыберите пункт меню (0-5): ").strip()  # Исправлено: было choise
        return int(choice)
    except ValueError:
        print('Ошибка: введите число от 0 до 5')
        return None


# Меню генератора паролей
def password_generator_menu():
    clear_screen()
    print('=' * 60)
    print('ГЕНЕРАТОР ПАРОЛЕЙ')
    print('=' * 60)

    try:
        length = int(input("\nВведите длину пароля (8-64): "))
        if length < 8 or length > 64:
            print('Ошибка: длина пароля должна быть от 8 до 64 символов')
            input('\nНажмите ENTER для продолжения...')
            return
    except ValueError:
        print('Ошибка: введите число')
        input('\nНажмите ENTER для продолжения...')
        return

    print('\nВыберите наборы символов: ')
    print('1. Только буквы (строчные и заглавные)')
    print('2. Буквы и цифры')
    print('3. Буквы, цифры и специальные символы (рекомендуется)')

    try:
        choice = int(input('\nВаш выбор (1-3): '))
    except ValueError:
        print('Ошибка: введите число от 1 до 3')
        input("\nНажмите ENTER для продолжения...")
        return

    if choice == 1:
        password = generate_password(length, use_digits=False, use_special=False)
        print(f"\nСгенерированный пароль: \033[92m{password}\033[0m")
    elif choice == 2:
        password = generate_password(length, use_digits=True, use_special=False)
        print(f"\nСгенерированный пароль: \033[92m{password}\033[0m")
    elif choice == 3:
        password = generate_password(length, use_digits=True, use_special=True)
        print(f"\nСгенерированный пароль: \033[92m{password}\033[0m")
    else:
        print('Ошибка: неверный выбор')
        input('\nНажмите ENTER для продолжения...')
        return

    print(f'\nДлина пароля: {len(password)} символов')
    print('Сохранен в буфер обмена (Скопировано!)')

    # Буфер обмена
    try:
        import pyperclip
        pyperclip.copy(password)
        print('Пароль скопирован в буфер обмена!')
    except ImportError:
        pass

    input('\nНажмите ENTER для возврата в меню...')


# Меню проверки хэша
def file_hash_menu():
    clear_screen()
    print('=' * 60)
    print('ПРОВЕРКА ХЭША ФАЙЛА (SHA-256)')
    print('=' * 60)

    # примеры
    print("\nПримеры путей:")
    print("test.txt (если файл в той же папке)")
    print("C:\\Users\\Name\\Desktop\\file.txt (полный путь)")
    print("..\\parent_folder\\file.txt (относительный путь)")

    file_path = input('\nВведите путь к файлу: ').strip()

    if not file_path:
        print('Ошибка: путь не может быть пустым')
        input('\nНажмите ENTER для продолжения...')
        return

    try:
        file_hash = calculate_file_hash(file_path)
        print(f'\n Хэш SHA-256 файла:')
        print(f'\033[93m{file_hash}\033[0m')

        compare = input('\nСравнить с другим хэшем? (y/n): ').lower()
        if compare == 'y' or compare == 'да':
            user_hash = input('Введите хэш для сравнения: ').strip()
            if user_hash.lower() == file_hash.lower():
                print('\nХэши совпадают')
            else:
                print('\nХэши не совпадают!')
                print(f'Ожидалось: {file_hash}')
                print(f'Получено: {user_hash}')
    except FileNotFoundError:
        print(f"\nОшибка: файл '{file_path}' не найден")
        print("Проверьте правильность пути и имя файла")
    except PermissionError:
        print(f"\nОшибка: нет доступа к файлу '{file_path}'")
    except Exception as e:
        print(f"\nОшибка: {e}")

    input("\nНажмите ENTER для возврата в меню...")


# Меню анализа логов
def log_analysis_menu():
    clear_screen()
    print("=" * 60)
    print("АНАЛИЗ ЛОГОВ НА ПОДОЗРИТЕЛЬНЫЕ СТРОКИ")
    print("=" * 60)

    # примеры
    print("\nПримеры лог-файлов:")
    print("test.log (если файл в той же папке)")
    print("C:\\Windows\\System32\\LogFiles\\... (системные логи)")
    print("access.log, error.log (веб-серверы)")

    file_path = input("\nВведите путь к лог-файлу: ").strip()

    if not file_path:
        print("Ошибка: путь не может быть пустым")
        input("\nНажмите ENTER для продолжения...")
        return

    print("\nКлючевые слова для поиска (через запятую):")
    print("По умолчанию: error, failed, unauthorized, denied, warning, critical")
    keywords_input = input("Ваши ключевые слова (Enter для значений по умолчанию): ").strip()

    if keywords_input:
        keywords = [k.strip().lower() for k in keywords_input.split(',') if k.strip()]
    else:
        keywords = ['error', 'failed', 'unauthorized', 'denied', 'warning', 'critical', 'hack', 'attack', 'breach']

    try:
        results = analyze_logs(file_path, keywords)

        print(f"\n" + "=" * 60)
        print(f"РЕЗУЛЬТАТЫ АНАЛИЗА:")
        print("=" * 60)
        print(f"Найдено подозрительных строк: {len(results)}")
        print(f"Ключевые слова: {', '.join(keywords)}")
        print(f"Файл: {file_path}")
        print("-" * 60)

        if results:
            print("\nНАЙДЕННЫЕ СТРОКИ:")
            for i, line in enumerate(results, 1):
                # Выделяем ключевые слова цветом
                for keyword in keywords:
                    if keyword in line.lower():
                        line = line.replace(keyword, f'\033[91m{keyword}\033[0m')
                print(f"{i:3}. {line[:120]}..." if len(line) > 120 else f"{i:3}. {line}")

            # Сохраняем результаты в файл
            save_results = input("\nСохранить результаты в файл? (y/n): ").lower()

            if save_results == 'y' or save_results == 'да':
                with open('log_analysis_results.txt', 'w', encoding='utf-8') as f:
                    f.write(f"Результаты анализа: {file_path}\n")
                    f.write(f"Найдено строк: {len(results)}\n")
                    f.write(f"Ключевые слова: {', '.join(keywords)}\n\n")
                    for line in results:
                        f.write(line + '\n')
                print("Результаты сохранены в 'log_analysis_results.txt'")
        else:
            print("\nПодозрительные строки не найдены. Файл чист.")

    except FileNotFoundError:
        print(f"\nОшибка: файл '{file_path}' не найден")
    except Exception as e:
        print(f"\nОшибка: {e}")

    input("\nНажмите ENTER для возврата в меню...")


# URL меню
def url_check_menu():
    clear_screen()
    print("=" * 60)
    print("ПРОВЕРКА ДОСТУПНОСТИ URL")
    print("=" * 60)

    # примеры
    print("\nПримеры URL для проверки:")
    print("https://google.com")
    print("https://github.com")
    print("http://localhost:8080")
    print("https://ya.ru")

    url = input("\nВведите URL для проверки: ").strip()

    if not url:
        print("Ошибка: URL не может быть пустым")
        input("\nНажмите Enter для продолжения...")
        return

    # добавляем транспортный протокол
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
        print(f"\nДобавлен протокол: {url}")

    try:
        print(f"\nПроверяем {url}...")
        status_code, response_time = check_url_availability(url)

        print("\n" + "=" * 60)
        print("РЕЗУЛЬТАТ ПРОВЕРКИ:")
        print("=" * 60)

        # Цветовая индикация по коду ответа
        if status_code == 200:
            print(f"Статус: \033[92m{status_code} OK\033[0m")
            print("Сайт доступен и работает нормально")
        elif 200 <= status_code < 300:
            print(f"Статус: \033[92m{status_code}\033[0m")
            print("Сайт доступен")
        elif 300 <= status_code < 400:
            print(f"Статус: \033[93m{status_code} Redirect\033[0m")
            print("Произошло перенаправление")
        elif status_code == 404:
            print(f"Статус: \033[91m{status_code} Not Found\033[0m")
            print("Страница не найдена")
        elif 400 <= status_code < 500:
            print(f"Статус: \033[91m{status_code} Client Error\033[0m")
            print("Ошибка на стороне клиента")
        elif 500 <= status_code < 600:
            print(f"Статус: \033[91m{status_code} Server Error\033[0m")
            print("Ошибка на стороне сервера")
        else:
            print(f"Статус: {status_code}")
            print("Нестандартный код ответа")

        print(f"Время ответа: {response_time:.2f} секунд")

    except ImportError:
        print("\nОшибка: библиотека requests не установлена")
        print("Установите её: pip install requests")
    except Exception as e:
        print(f"\nОшибка: {e}")
        print("Проверьте:")
        print("1. Правильность URL")
        print("2. Интернет-соединение")
        print("3. Доступность сайта")

    input("\nНажмите ENTER для возврата в меню...")


# шифр расшифр меню
def encryption_menu():
    clear_screen()
    print("=" * 60)
    print("ШИФРОВАНИЕ/РАСШИФРОВАНИЕ СТРОКИ")
    print("=" * 60)

    print("\nВыберите действие:")
    print("1. Зашифровать строку")
    print("2. Расшифровать строку")
    print("3. Вернуться в меню")

    try:
        choice = int(input("\nВаш выбор (1-3): "))
    except ValueError:
        print("Ошибка: введите число 1, 2 или 3")
        input("\nНажмите ENTER для продолжения...")
        return

    # шифр
    if choice == 1:
        clear_screen()
        print("=" * 60)
        print("ШИФРОВАНИЕ СТРОКИ")
        print("=" * 60)

        text = input("\nВведите строку для шифрования: ").strip()
        if not text:
            print("Ошибка: строка не может быть пустой")
            input("\nНажмите ENTER для продолжения...")
            return

        password = input("Введите пароль для шифрования: ").strip()
        if not password:
            print("Ошибка: пароль не может быть пустым")
            input("\nНажмите ENTER для продолжения...")
            return

        try:
            encrypted = encrypt_decrypt_string(text, password, mode='encrypt')
            print(f"\nИсходный текст: {text}")
            print(f"Зашифрованная строка:")
            print(f"\033[93m{encrypted}\033[0m")
            print(f"\nДлина зашифрованной строки: {len(encrypted)} символов")

            # save
            save_to_file = input("\nСохранить в файл? (y/n): ").lower()
            if save_to_file == 'y' or save_to_file == 'да':
                with open('encrypted.txt', 'w', encoding='utf-8') as f:
                    f.write(f"Зашифрованный текст:\n")
                    f.write(encrypted + '\n')
                    f.write(f"\nПароль: {password}\n")
                print("Сохранено в 'encrypted.txt'")

        except ImportError:
            print("\nОшибка: библиотека cryptography не установлена")
            print("Установите её: pip install cryptography")
        except Exception as e:
            print(f"\nОшибка: {e}")

    # РАСШИФР
    elif choice == 2:
        clear_screen()
        print("=" * 60)
        print("РАСШИФРОВАНИЕ СТРОКИ")
        print("=" * 60)

        encrypted_text = input("\nВведите строку для расшифрования: ").strip()
        if not encrypted_text:
            print("Ошибка: строка не может быть пустой")
            input("\nНажмите ENTER для продолжения...")
            return

        password = input("Введите пароль для расшифрования: ").strip()
        if not password:
            print("Ошибка: пароль не может быть пустым")
            input("\nНажмите ENTER для продолжения...")
            return

        try:
            decrypted = encrypt_decrypt_string(encrypted_text, password, mode='decrypt')
            print(f"\nЗашифрованная строка: {encrypted_text[:50]}..." if len(
                encrypted_text) > 50 else f"Зашифрованная строка: {encrypted_text}")
            print(f"Расшифрованная строка:")
            print(f"\033[92m{decrypted}\033[0m")

        except ImportError:
            print("\nОшибка: библиотека cryptography не установлена")
            print("Установите её: pip install cryptography")
        except Exception as e:
            print(f"\nОшибка при расшифровании: {e}")
            print("\nВозможные причины:")
            print("1. Неверный пароль")
            print("2. Неправильный формат зашифрованной строки")
            print("3. Поврежденные данные")

    elif choice == 3:
        return

    else:
        print("Ошибка: неверный выбор")

    input("\nНажмите ENTER для возврата в меню...")


# ОСНОВА
def main():
    clear_screen()
    print_header()

    while True:
        print_menu()
        choice = get_user_choice()

        if choice is None:
            continue

        if choice == 0:
            print("\n" + "=" * 60)
            print("До свидания! Спасибо за использование программы!")
            print("=" * 60)
            break
        elif choice == 1:
            password_generator_menu()
            clear_screen()
            print_header()
        elif choice == 2:
            file_hash_menu()
            clear_screen()
            print_header()
        elif choice == 3:
            log_analysis_menu()
            clear_screen()
            print_header()
        elif choice == 4:
            url_check_menu()
            clear_screen()
            print_header()
        elif choice == 5:
            encryption_menu()
            clear_screen()
            print_header()
        else:
            print("Ошибка: выберите пункт от 0 до 5")
            input("\nНажмите Enter для продолжения...")
            clear_screen()
            print_header()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nПрограмма прервана пользователем")
        sys.exit(0)
    except Exception as e:
        print(f"\nНеожиданная ошибка: {e}")
        input("Нажмите Enter для выхода...")
        sys.exit(1)




















#!/usr/bin/env python3
"""
Мини-набор утилит безопасности
Главное меню программы
"""

import security_functions

def main():
    print("=" * 50)
    print("МИНИ-НАБОР УТИЛИТ БЕЗОПАСНОСТИ")
    print("=" * 50)
    
    # Демонстрация функций
    password = security_functions.generate_password()
    print(f"Пример пароля: {password}")
    
    hash_example = security_functions.calculate_hash("test")
    print(f"Пример хэша: {hash_example[:16]}...")
    
    print("\nФункции готовы к использованию!")

if __name__ == "__main__":
    main()

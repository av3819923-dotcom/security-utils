

def debug_example():
    print("Начало отладки...")
    
    # Точка останова для отладки
    breakpoint()  # Используется pdb для отладки
    
    x = 10
    y = 20
    result = x + y
    
    print(f"Результат: {x} + {y} = {result}")
    
    # Еще одна точка останова
    breakpoint()
    
    return result

if __name__ == "__main__":
    debug_example()
    print("Отладка завершена!")

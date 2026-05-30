gitHub = "https://github.com/TimurMaksutov/-_-_calculator.git"

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Ошибка: Введите корректное число (целое или дробное).")

def get_operation():
    valid_ops = {'+', '-', '*', '/'}
    while True:
        op = input("Выберите операцию (+, -, *, /): ").strip()
        if op in valid_ops:
            return op
        print("Ошибка: Недопустимая операция. Используйте +, -, * или /.")

def calculate(num1, op, num2):
    if op == '+':
        return num1 + num2
    elif op == '-':
        return num1 - num2
    elif op == '*':
        return num1 * num2
    elif op == '/':
        if num2 == 0:
            print("Ошибка: Деление на ноль.")
            return None
        return num1 / num2
    return None

def main():
    history = []

    while True:
        print("\n--- Новое вычисление ---")
        a = get_number("Введите первое число: ")
        operation = get_operation()
        b = get_number("Введите второе число: ")

        result = calculate(a, operation, b)

        if result is not None:
            record = f"{a} {operation} {b} = {result}"
            print(f"Результат: {result}")
            history.append(record)

        while True:
            cont = input("Хотите продолжить? (да/нет): ").strip().lower()
            if cont in ('да', 'нет'):
                break
            print("Пожалуйста, введите 'да' или 'нет'.")

        if cont == 'нет':
            break

    print("\nИстория вычислений:")
    if history:
        for entry in history:
            print(entry)
    else:
        print("Нет сохранённых вычислений.")

if __name__ == "__main__":
    main()
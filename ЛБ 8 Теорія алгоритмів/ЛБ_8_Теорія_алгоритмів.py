"""
Лабораторна робота № 8
Тема: "Рекурсивні алгоритми."
Варіант / номер у списку: n = 25 -> factorial(n + 3) = factorial(28)
Реалізовані функції:
- factorial_recursive(k): рекурсивне обчислення факторіалу з трасуванням викликів
- fibonacci_recursive(m): рекурсивне обчислення m-го числа Фібоначчі
- Інтерактивне консольне меню та контрольний приклад
"""

import sys


def factorial_recursive(k: int, depth: int = 0, trace: bool = False) -> int:
    """Обчислює факторіал k! рекурсивно з опціональним виводом послідовності викликів."""
    if k < 0:
        raise ValueError("Факторіал визначений лише для невід'ємних цілих чисел.")
    indent = "  " * depth
    if trace:
        print(f"{indent}-> виклик factorial({k})")
    if k == 0 or k == 1:
        if trace:
            print(f"{indent}<- базовий випадок factorial({k}) = 1")
        return 1
    res = k * factorial_recursive(k - 1, depth + 1, trace)
    if trace:
        print(f"{indent}<- повернення factorial({k}) = {res}")
    return res


def fibonacci_recursive(m: int) -> int:
    """Обчислює m-те число Фібоначчі рекурсивно (F(0)=0, F(1)=1)."""
    if m < 0:
        raise ValueError("Індекс числа Фібоначчі має бути невід'ємним цілим числом.")
    if m == 0:
        return 0
    if m == 1:
        return 1
    return fibonacci_recursive(m - 1) + fibonacci_recursive(m - 2)


def print_call_sequence(n: int):
    """Демонструє послідовність виклику функцій при factorial(n + 3)."""
    target = n + 3
    print(f"\nПослідовність викликів для factorial({n} + 3) = factorial({target}):")
    calls = [f"factorial({k})" for k in range(target, -1, -1)]
    print("Прямий хід (занурення у стек викликів):")
    print("  " + " -> ".join(calls))
    print("Базовий випадок:")
    print("  factorial(0) = 1")
    print("Зворотний хід (розкручування стека викликів):")
    acc = 1
    returns = ["factorial(0) = 1"]
    for k in range(1, target + 1):
        acc *= k
        returns.append(f"factorial({k}) = {acc}")
    print("  " + " -> ".join(returns))


def control_example():
    """Контрольний приклад (для n = 25: обчислюється factorial(28) та числа Фібоначчі)."""
    n = 25
    target = n + 3  # 28
    print("\n=== КОНТРОЛЬНИЙ ПРИКЛАД (n = 25) ===")
    print_call_sequence(n)
    fact_val = factorial_recursive(target, trace=False)
    print(f"\nРезультат factorial({n} + 3) = factorial({target}) = {fact_val}")

    print("\nПриклад обчислення чисел Фібоначчі (індекси 0..10):")
    fib_series = [str(fibonacci_recursive(i)) for i in range(11)]
    print("  F(0..10): " + ", ".join(fib_series))
    print(f"  F(10) = {fibonacci_recursive(10)}")


def main():
    sys.setrecursionlimit(5000)

    while True:
        print("\n" + "=" * 52)
        print("ЛАБОРАТОРНА РОБОТА № 8: РЕКУРСИВНІ АЛГОРИТМИ")
        print("=" * 52)
        print("1. Запустити контрольний приклад (n = 25 -> factorial(28))")
        print("2. Обчислити factorial(n + 3) із трасуванням викликів")
        print("3. Обчислити m-те число Фібоначчі")
        print("0. Вихід")
        print("=" * 52)

        choice = input("Оберіть пункт меню: ").strip()

        if choice == "1":
            control_example()

        elif choice == "2":
            try:
                n_val = int(input("Введіть номер у списку n (наприклад, 25): "))
                target = n_val + 3
                show_full_trace = input("Показати детальне трасування кожного кроку? (так/ні): ").strip().lower() in ("так", "y", "yes", "1")
                print_call_sequence(n_val)
                if show_full_trace and target <= 60:
                    print("\nДетальне трасування стека викликів:")
                    ans = factorial_recursive(target, trace=True)
                else:
                    ans = factorial_recursive(target, trace=False)
                print(f"\nfactorial({n_val} + 3) = factorial({target}) = {ans}")
            except ValueError as exc:
                print(f"Помилка введення: {exc}")

        elif choice == "3":
            try:
                m_val = int(input("Введіть номер числа Фібоначчі m (>= 0): "))
                if m_val > 35:
                    print("Увага: наївна рекурсія для m > 35 може виконуватись довго.")
                res_fib = fibonacci_recursive(m_val)
                print(f"F({m_val}) = {res_fib}")
            except ValueError as exc:
                print(f"Помилка введення: {exc}")

        elif choice == "0":
            print("Роботу завершено.")
            break

        else:
            print("Невірний вибір. Спробуйте ще раз.")


if __name__ == "__main__":
    main()
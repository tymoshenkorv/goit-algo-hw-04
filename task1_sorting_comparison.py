"""
Домашнє завдання: Порівняння алгоритмів сортування
Порівняння merge sort, insertion sort та Timsort (вбудований sorted)
"""

import timeit
import random


def merge_sort(arr):
    """
    Сортування злиттям (Merge Sort)
    Складність: O(n log n) у всіх випадках
    """
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    """
    Допоміжна функція для злиття двох відсортованих масивів
    """
    merged = []
    left_index = 0
    right_index = 0

    # Порівнюємо елементи з лівого та правого масивів і додаємо менший
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    # Додаємо залишки
    merged.extend(left[left_index:])
    merged.extend(right[right_index:])

    return merged


def insertion_sort(arr):
    """
    Сортування вставками (Insertion Sort)
    Складність: O(n²) у гіршому випадку, O(n) у найкращому
    """
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def timsort(arr):
    """
    Вбудоване сортування Python (Timsort)
    Гібридний алгоритм: merge sort + insertion sort
    Складність: O(n log n) у гіршому випадку, O(n) у найкращому
    """
    return sorted(arr)


def generate_data(size, data_type="random"):
    """
    Генерує тестові дані різних типів

    Args:
        size: розмір масиву
        data_type: тип даних ('random', 'sorted', 'reverse', 'nearly_sorted')
    """
    if data_type == "random":
        return [random.randint(0, 10000) for _ in range(size)]
    elif data_type == "sorted":
        return list(range(size))
    elif data_type == "reverse":
        return list(range(size, 0, -1))
    elif data_type == "nearly_sorted":
        arr = list(range(size))
        # Робимо кілька випадкових перестановок
        for _ in range(size // 20):
            i, j = random.randint(0, size - 1), random.randint(0, size - 1)
            arr[i], arr[j] = arr[j], arr[i]
        return arr


def test_algorithm(algorithm, data, number=1):
    """
    Вимірює час виконання алгоритму сортування
    """
    # Для insertion_sort потрібно копіювати дані, бо він змінює масив
    if algorithm.__name__ == "insertion_sort":
        timer = timeit.Timer(lambda: algorithm(data.copy()))
    else:
        timer = timeit.Timer(lambda: algorithm(data))

    time = timer.timeit(number=number)
    return time


def run_comparison():
    """
    Виконує порівняння алгоритмів на різних наборах даних
    """
    algorithms = [
        ("Merge Sort", merge_sort),
        ("Insertion Sort", insertion_sort),
        ("Timsort (sorted)", timsort),
    ]

    # Різні розміри масивів
    sizes = [100, 1000, 5000, 10000]

    # Типи даних
    data_types = [
        ("Випадкові дані", "random"),
        ("Відсортовані дані", "sorted"),
        ("Зворотно відсортовані", "reverse"),
        ("Майже відсортовані", "nearly_sorted"),
    ]

    print("=" * 80)
    print("ПОРІВНЯННЯ АЛГОРИТМІВ СОРТУВАННЯ")
    print("=" * 80)

    for data_name, data_type in data_types:
        print(f"\n{'=' * 80}")
        print(f"ТИП ДАНИХ: {data_name}")
        print(f"{'=' * 80}")

        for size in sizes:
            print(f"\n{'Розмір масиву:':<25} {size:>10}")
            print("-" * 80)

            # Генеруємо дані
            data = generate_data(size, data_type)

            # Визначаємо кількість повторень (менше для великих масивів)
            number = max(1, 10 // (size // 1000 + 1))

            for algo_name, algorithm in algorithms:
                try:
                    time = test_algorithm(algorithm, data, number=number)
                    avg_time = time / number
                    print(f"{algo_name:<25} {avg_time:>10.6f} сек")
                except Exception as e:
                    print(f"{algo_name:<25} Помилка: {str(e)}")

    # Додаткове тестування на дуже великих масивах
    print(f"\n{'=' * 80}")
    print("ТЕСТУВАННЯ НА ВЕЛИКИХ МАСИВАХ (тільки ефективні алгоритми)")
    print(f"{'=' * 80}")

    large_sizes = [50000, 100000]
    efficient_algorithms = [("Merge Sort", merge_sort), ("Timsort (sorted)", timsort)]

    for size in large_sizes:
        print(f"\n{'Розмір масиву:':<25} {size:>10}")
        print("-" * 80)

        data = generate_data(size, "random")

        for algo_name, algorithm in efficient_algorithms:
            time = test_algorithm(algorithm, data, number=1)
            print(f"{algo_name:<25} {time:>10.6f} сек")


def print_conclusions():
    """
    Виводить висновки на основі проведеного аналізу
    """
    print("\n" + "=" * 80)
    print("ВИСНОВКИ")
    print("=" * 80)
    print("""
1. INSERTION SORT (Сортування вставками):
   - Найповільніший на великих масивах O(n²)
   - Ефективний на малих масивах (до 100 елементів)
   - Чудово працює на майже відсортованих даних O(n)
   - Простий у реалізації та не потребує додаткової пам'яті

2. MERGE SORT (Сортування злиттям):
   - Стабільна продуктивність O(n log n) на всіх типах даних
   - Передбачуваний час виконання незалежно від порядку елементів
   - Потребує додаткову пам'ять O(n)
   - Ефективний для великих масивів

3. TIMSORT (Вбудований sorted):
   - Найефективніший у більшості випадків
   - Поєднує переваги merge sort та insertion sort
   - Адаптується до структури даних (O(n) до O(n log n))
   - Використовує insertion sort для малих підмасивів (<64 елементи)
   - Оптимізований для реальних даних (часто частково відсортованих)

4. ЗАГАЛЬНІ ВИСНОВКИ:
   ✓ Timsort є найкращим вибором для загального використання
   ✓ Його гібридна природа забезпечує оптимальну продуктивність
   ✓ Вбудовані алгоритми Python високо оптимізовані на рівні C
   ✓ Писати власні алгоритми варто лише для специфічних задач
   ✓ Для навчання корисно розуміти як працюють базові алгоритми

5. ПРАКТИЧНІ РЕКОМЕНДАЦІЇ:
   → Використовуйте sorted() або .sort() для повсякденних задач
   → Розумійте складність алгоритмів для вибору правильного підходу
   → Враховуйте тип даних: майже відсортовані дані сортуються швидше
   → Пам'ятайте про компроміс між часом виконання та використанням пам'яті
""")
    print("=" * 80)


if __name__ == "__main__":
    # Встановлюємо seed для відтворюваності результатів
    random.seed(42)

    # Виконуємо порівняння
    run_comparison()

    # Виводимо висновки
    print_conclusions()

"""
Необов'язкове завдання: Об'єднання k відсортованих списків
Реалізація функції merge_k_lists для злиття декількох відсортованих списків
"""

import heapq


def merge_two_lists(list1, list2):
    """
    Допоміжна функція для злиття двох відсортованих списків
    Базується на алгоритмі merge з merge sort

    Складність: O(n + m), де n та m - довжини списків
    """
    merged = []
    i = j = 0

    # Порівнюємо елементи з обох списків і додаємо менший
    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            merged.append(list1[i])
            i += 1
        else:
            merged.append(list2[j])
            j += 1

    # Додаємо залишки
    merged.extend(list1[i:])
    merged.extend(list2[j:])

    return merged


def merge_k_lists_sequential(lists):
    """
    Підхід 1: Послідовне злиття списків
    Зливаємо списки один за одним

    Складність: O(k*n), де k - кількість списків, n - загальна кількість елементів
    Не оптимально, бо перші списки обробляються багато разів
    """
    if not lists:
        return []

    result = lists[0]
    for i in range(1, len(lists)):
        result = merge_two_lists(result, lists[i])

    return result


def merge_k_lists_divide_conquer(lists):
    """
    Підхід 2: Злиття через поділ (Divide and Conquer)
    Зливаємо списки парами, подібно до merge sort

    Складність: O(n * log k), де k - кількість списків, n - загальна кількість елементів
    Це оптимальний підхід, бо кожен елемент обробляється log k разів
    """
    if not lists:
        return []
    if len(lists) == 1:
        return lists[0]

    # Ділимо список списків на дві половини
    mid = len(lists) // 2
    left = merge_k_lists_divide_conquer(lists[:mid])
    right = merge_k_lists_divide_conquer(lists[mid:])

    # Зливаємо дві половини
    return merge_two_lists(left, right)


def merge_k_lists_heap(lists):
    """
    Підхід 3: Використання мінімальної купи (heap)
    Зберігаємо в купі перші елементи всіх списків

    Складність: O(n * log k), де k - кількість списків, n - загальна кількість елементів
    Ефективний за пам'яттю, бо зберігає в купі лише k елементів
    """
    heap = []
    result = []

    # Додаємо перший елемент кожного списку в купу
    # Формат: (значення, індекс_списку, індекс_елемента_в_списку)
    for list_idx, lst in enumerate(lists):
        if lst:  # Перевіряємо, що список не порожній
            heapq.heappush(heap, (lst[0], list_idx, 0))

    # Поки в купі є елементи
    while heap:
        val, list_idx, element_idx = heapq.heappop(heap)
        result.append(val)

        # Якщо в цьому списку є ще елементи, додаємо наступний в купу
        if element_idx + 1 < len(lists[list_idx]):
            next_val = lists[list_idx][element_idx + 1]
            heapq.heappush(heap, (next_val, list_idx, element_idx + 1))

    return result


# Основна функція (використовуємо найефективніший підхід)
def merge_k_lists(lists):
    """
    Об'єднує k відсортованих списків у один відсортований список

    Args:
        lists: список відсортованих списків

    Returns:
        відсортований список, що містить всі елементи з вхідних списків

    Використовує підхід "поділ і володарюй" для оптимальної продуктивності
    """
    return merge_k_lists_divide_conquer(lists)


def test_merge_k_lists():
    """
    Тестує всі реалізації функції merge_k_lists
    """
    print("=" * 80)
    print("ТЕСТУВАННЯ ФУНКЦІЇ MERGE_K_LISTS")
    print("=" * 80)

    # Тестові випадки
    test_cases = [
        {
            "name": "Приклад з завдання",
            "input": [[1, 4, 5], [1, 3, 4], [2, 6]],
            "expected": [1, 1, 2, 3, 4, 4, 5, 6],
        },
        {"name": "Порожній список", "input": [], "expected": []},
        {
            "name": "Один список",
            "input": [[1, 2, 3, 4, 5]],
            "expected": [1, 2, 3, 4, 5],
        },
        {
            "name": "Списки з одним елементом",
            "input": [[5], [1], [3], [2], [4]],
            "expected": [1, 2, 3, 4, 5],
        },
        {
            "name": "Списки різної довжини",
            "input": [[1, 3, 5, 7, 9], [2, 4], [6, 8, 10, 11, 12]],
            "expected": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
        },
        {
            "name": "Списки з від'ємними числами",
            "input": [[-5, -1, 3], [-4, 0, 2], [-3, 1, 4]],
            "expected": [-5, -4, -3, -1, 0, 1, 2, 3, 4],
        },
        {
            "name": "Списки з повтореннями",
            "input": [[1, 1, 1], [2, 2, 2], [1, 2, 3]],
            "expected": [1, 1, 1, 1, 2, 2, 2, 2, 3],
        },
        {
            "name": "Деякі порожні списки",
            "input": [[1, 3, 5], [], [2, 4], []],
            "expected": [1, 2, 3, 4, 5],
        },
    ]

    # Методи для тестування
    methods = [
        ("Послідовне злиття", merge_k_lists_sequential),
        ("Поділ і володарюй", merge_k_lists_divide_conquer),
        ("З використанням купи", merge_k_lists_heap),
    ]

    for test_case in test_cases:
        print(f"\nТест: {test_case['name']}")
        print(f"Вхідні дані: {test_case['input']}")
        print(f"Очікуваний результат: {test_case['expected']}")
        print("-" * 80)

        for method_name, method in methods:
            result = method(test_case["input"])
            status = "✓ PASS" if result == test_case["expected"] else "✗ FAIL"
            print(f"{method_name:<30} {status:<10} Результат: {result}")

    print("\n" + "=" * 80)


def compare_performance():
    """
    Порівнює продуктивність різних підходів
    """
    import timeit
    import random

    print("\n" + "=" * 80)
    print("ПОРІВНЯННЯ ПРОДУКТИВНОСТІ РІЗНИХ ПІДХОДІВ")
    print("=" * 80)

    # Генеруємо тестові дані
    test_sizes = [
        (10, 100),  # 10 списків по 100 елементів
        (50, 100),  # 50 списків по 100 елементів
        (100, 50),  # 100 списків по 50 елементів
    ]

    methods = [
        ("Послідовне злиття", merge_k_lists_sequential),
        ("Поділ і володарюй", merge_k_lists_divide_conquer),
        ("З використанням купи", merge_k_lists_heap),
    ]

    for k, n in test_sizes:
        print(f"\nКількість списків: {k}, Елементів у кожному: {n}")
        print("-" * 80)

        # Генеруємо k відсортованих списків по n елементів
        lists = []
        for _ in range(k):
            lst = sorted([random.randint(0, 1000) for _ in range(n)])
            lists.append(lst)

        for method_name, method in methods:
            time = timeit.timeit(lambda: method(lists), number=10) / 10
            print(f"{method_name:<30} {time:.6f} сек")

    print("=" * 80)


def print_complexity_analysis():
    """
    Виводить аналіз складності різних підходів
    """
    print("\n" + "=" * 80)
    print("АНАЛІЗ СКЛАДНОСТІ АЛГОРИТМІВ")
    print("=" * 80)
    print("""
Нехай:
- k - кількість списків
- n - загальна кількість елементів у всіх списках
- avg_len - середня довжина одного списку (n/k)

1. ПОСЛІДОВНЕ ЗЛИТТЯ:
   Часова складність: O(k * n)
   Просторова складність: O(n)

   Пояснення: Зливаємо списки один за одним. Перший список зливається
   з другим, результат з третім і т.д. Перші елементи обробляються k разів.

   Недолік: Неефективно для великої кількості списків.

2. ПОДІЛ І ВОЛОДАРЮЙ (DIVIDE AND CONQUER):
   Часова складність: O(n * log k)
   Просторова складність: O(n) + O(log k) для рекурсії

   Пояснення: Подібно до merge sort, ділимо списки на половини і зливаємо
   рекурсивно. Глибина рекурсії log k, на кожному рівні обробляємо всі n елементів.

   Перевага: Оптимальна часова складність.

3. З ВИКОРИСТАННЯМ КУПИ (HEAP):
   Часова складність: O(n * log k)
   Просторова складність: O(k) для купи + O(n) для результату

   Пояснення: Зберігаємо в мінімальній купі по одному елементу з кожного списку.
   Для кожного з n елементів виконуємо операції з купою (log k).

   Перевага: Ефективне використання пам'яті (купа містить лише k елементів).
   Зручно для роботи з потоками даних.

ВИСНОВОК:
→ Підходи 2 і 3 мають однакову часову складність O(n * log k) - оптимально
→ Підхід 3 (купа) краще за пам'яттю, підхід 2 простіший у реалізації
→ Підхід 1 варто використовувати лише для малої кількості списків (k < 5)
→ Для реальних застосувань рекомендується підхід з купою (heapq)
""")
    print("=" * 80)


if __name__ == "__main__":
    # Запускаємо тести
    test_merge_k_lists()

    # Порівнюємо продуктивність
    compare_performance()

    # Виводимо аналіз складності
    print_complexity_analysis()

    # Приклад використання з завдання
    print("\n" + "=" * 80)
    print("ПРИКЛАД ВИКОРИСТАННЯ (з умови завдання)")
    print("=" * 80)

    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    merged_list = merge_k_lists(lists)
    print(f"\nВхідні списки: {lists}")
    print(f"Відсортований список: {merged_list}")
    print("\n" + "=" * 80)

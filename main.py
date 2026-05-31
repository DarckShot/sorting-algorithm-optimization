import csv
import random
import sys
from time import perf_counter



def generate_array(size, min_value=0, max_value=10000):
    """Сгенерировать список случайных целых чисел заданного размера."""
    if size <= 0:
        raise ValueError("Размер массива должен быть положительным.")
    # Случайные значения имитируют реальный несортированный ввод.
    return [random.randint(min_value, max_value) for _ in range(size)]


def bubble_sort(values):
    """Отсортировать список пузырьковой сортировкой и вернуть новый список."""
    if values is None:
        raise ValueError("Входной список не может быть None.")

    data = list(values)
    n = len(data)

    # Классическая пузырьковая сортировка с досрочным выходом.
    for i in range(n):
        swapped = False
        for j in range(0, n - 1 - i):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                swapped = True
        if not swapped:
            break

    return data


def measure_sort_time(sort_func, values):
    """Измерить время работы сортировки и вернуть (время, результат)."""
    if not callable(sort_func):
        raise TypeError("sort_func должен быть вызываемым объектом.")

    # perf_counter дает максимальное доступное разрешение таймера.
    start = perf_counter()
    result = sort_func(values)
    elapsed = perf_counter() - start
    return elapsed, result


def save_results_csv(results, file_path):
    """Сохранить список результатов в CSV-файл."""
    with open(file_path, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(
            csv_file, fieldnames=["размер", "bubble_sort_с", "sorted_с"]
        )
        writer.writeheader()
        for row in results:
            writer.writerow(
                {
                    "размер": row["размер"],
                    "bubble_sort_с": row["bubble_sort_с"],
                    "sorted_с": row["sorted_с"],
                }
            )


def build_plot(results, file_path):
    """Построить и сохранить график по результатам измерений."""
    try:
        import matplotlib.pyplot as plt
    except ImportError as exc:
        raise RuntimeError(
            "Для построения графика нужен matplotlib. Установите его и повторите."
        ) from exc

    sizes = [row["размер"] for row in results]
    bubble_times = [row["bubble_sort_с"] for row in results]
    sorted_times = [row["sorted_с"] for row in results]

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(sizes, bubble_times, marker="o", label="пузырьковая сортировка")
    ax.plot(sizes, sorted_times, marker="o", label="sorted()")
    ax.set_title("Сравнение времени сортировки")
    ax.set_xlabel("Размер массива")
    ax.set_ylabel("Время, секунды")
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.legend()

    fig.tight_layout()
    fig.savefig(file_path)
    plt.close(fig)


def print_results_table(results):
    """Вывести в консоль простую таблицу результатов."""
    header = f"{'Размер':>6} | {'Пузырьковая (с)':>16} | {'sorted() (с)':>13}"
    print(header)
    print("-" * len(header))
    for row in results:
        print(
            f"{row['размер']:>6} | "
            f"{row['bubble_sort_с']:>16.6f} | "
            f"{row['sorted_с']:>13.6f}"
        )


def run_experiments(sizes):
    """Запустить эксперименты по сортировке и вернуть список результатов."""
    results = []

    for size in sizes:
        # Один и тот же массив используется для честного сравнения.
        data = generate_array(size)

        bubble_time, bubble_sorted = measure_sort_time(bubble_sort, data)
        built_in_time, built_in_sorted = measure_sort_time(sorted, data)

        # Проверяем, что оба алгоритма дают одинаковый результат.
        if bubble_sorted != built_in_sorted:
            raise RuntimeError("Результаты сортировки не совпадают.")

        results.append(
            {
                "размер": size,
                "bubble_sort_с": bubble_time,
                "sorted_с": built_in_time,
            }
        )

    return results


def main():
    """Точка входа: запускает эксперименты и сохраняет результаты."""
    try:
        # Фиксированное зерно делает результаты воспроизводимыми.
        random.seed(42)
        sizes = [500, 1000, 2000, 5000]

        results = run_experiments(sizes)
        print_results_table(results)

        save_results_csv(results, "results.csv")
        build_plot(results, "graph.png")
    except Exception as exc:  # noqa: BLE001 - simple educational script
        print(f"Ошибка: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

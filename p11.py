from pathlib import Path
import pandas as pd
import numpy as np


def analyze_distribution():

    # путь к Excel через pathlib
    file_path = Path.home() / "Downloads" / "malaria.xlsx"

    df = pd.read_excel(file_path)

    # берем числовые данные (2 столбец)
    x = df.iloc[:, 1].dropna().to_numpy()

    # объем выборки
    n = len(x)

    # ======================
    # Числовые характеристики
    # ======================
    mean = np.mean(x)
    std = np.std(x, ddof=1)

    variation = (std / mean) * 100

    skewness = np.mean(((x - mean) / std) ** 3)
    kurtosis = np.mean(((x - mean) / std) ** 4) - 3

    # ======================
    # Вывод результатов
    # ======================
    print("\nДополнительные числовые характеристики распределения\n")

    print("Объём выборки:")
    print("n =", n, "\n")

    print("Выборочное среднее:")
    print("x̄ =", mean, "\n")

    print("Стандартное отклонение:")
    print("s =", std, "\n")

    print("Коэффициент вариации:")
    print("V = s / x̄ * 100%")
    print("V =", variation, "%\n")

    print("Коэффициент асимметрии:")
    print("A =", skewness)

    if skewness > 0:
        print("Распределение имеет правостороннюю асимметрию.\n")
    elif skewness < 0:
        print("Распределение имеет левостороннюю асимметрию.\n")
    else:
        print("Распределение симметрично.\n")

    print("Коэффициент эксцесса:")
    print("E =", kurtosis)

    if kurtosis > 0:
        print("Распределение имеет более тяжёлые хвосты и более острую вершину, чем нормальное.")
    elif kurtosis < 0:
        print("Распределение более плоское по сравнению с нормальным.")
    else:
        print("Распределение близко к нормальному.")
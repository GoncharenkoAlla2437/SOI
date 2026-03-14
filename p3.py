from pathlib import Path
import pandas as pd
import numpy as np


def basic_statistics():
    # путь к файлу
    file_path = Path.home() / "Downloads" / "malaria.xlsx"

    # чтение Excel
    df = pd.read_excel(file_path)

    # 1-й столбец — страны, 2-й — числовые значения
    countries = df.iloc[:, 0]
    x = df.iloc[:, 1].dropna().to_numpy(dtype=float)

    n = len(x)

    # основные характеристики
    mean_value = np.mean(x)
    var_biased = np.var(x, ddof=0)
    var_unbiased = np.var(x, ddof=1)
    std_value = np.std(x, ddof=1)
    median_value = np.median(x)
    mad_value = np.mean(np.abs(x - mean_value))

    q1 = np.percentile(x, 25)
    q3 = np.percentile(x, 75)
    iqr = q3 - q1
    quartile_semisum = (q1 + q3) / 2

    min_value = np.min(x)
    max_value = np.max(x)
    sample_range = max_value - min_value
    extreme_semisum = (min_value + max_value) / 2

    # асимметрия и эксцесс по формулам из задания
    m2 = np.mean((x - mean_value) ** 2)
    m3 = np.mean((x - mean_value) ** 3)
    m4 = np.mean((x - mean_value) ** 4)

    skewness = m3 / (m2 ** 1.5)
    kurtosis = m4 / (m2 ** 2) - 3

    # поиск стран с минимумом и максимумом
    min_country = countries.iloc[np.argmin(x)]
    max_country = countries.iloc[np.argmax(x)]

    # вывод
    print("Основные числовые характеристики")
    print()
    print(f"Количество субъектов (n): {n}")
    print()
    print(f"Среднее выборочное: {mean_value}")
    print()
    print(f"Выборочная дисперсия (смещённая): {var_biased}")
    print(f"Выборочная дисперсия (несмещённая): {var_unbiased}")
    print()
    print(f"Выборочное стандартное отклонение: {std_value}")
    print()
    print(f"Медиана: {median_value}")
    print()
    print(f"Выборочное абсолютное отклонение: {mad_value}")
    print()
    print(f"Q1 (нижний квартиль): {q1}")
    print(f"Q3 (верхний квартиль): {q3}")
    print()
    print(f"Интерквартильная широта (IQR): {iqr}")
    print()
    print(f"Полусумма квартилей: {quartile_semisum}")
    print()
    print(f"Минимум: {min_value}")
    print(f"Максимум: {max_value}")
    print()
    print(f"Размах выборки: {sample_range}")
    print()
    print(f"Полусумма экстремальных элементов: {extreme_semisum}")
    print()
    print(f"Выборочная асимметрия: {skewness}")
    print(f"Выборочный эксцесс: {kurtosis}")
    print()

    # дополнительный вывод со странами
    print("Экстремальные элементы:")
    print(f"Минимум: {min_value} ({min_country})")
    print(f"Максимум: {max_value} ({max_country})")
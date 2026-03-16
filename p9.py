import pandas as pd
from pathlib import Path


def additional_calculations() -> None:
    # путь к файлу (как в твоём пункте с графиком)
    file_path = Path.home() / "Downloads" / "malaria.xlsx"

    df = pd.read_excel(file_path, sheet_name="norm")

    # извлекаем столбцы
    countries = df.iloc[:, 0]
    values = df.iloc[:, 1]

    sample = pd.to_numeric(values, errors="coerce").dropna()

    mean_value = sample.mean()
    std_value = sample.std(ddof=1)
    median_value = sample.median()
    q1 = sample.quantile(0.25)
    q3 = sample.quantile(0.75)

    # коэффициент вариации
    cv = std_value / mean_value * 100

    # коэффициент осцилляции
    oscillation = (sample.max() - sample.min()) / mean_value

    # коэффициент квартильной вариации
    quartile_variation = (q3 - q1) / (q3 + q1)

    # отношение среднего к медиане
    mean_median_ratio = mean_value / median_value

    print("\nДополнительные числовые показатели:")
    print(f"Коэффициент вариации: {cv:.2f}%")
    print(f"Коэффициент осцилляции: {oscillation:.4f}")
    print(f"Коэффициент квартильной вариации: {quartile_variation:.4f}")
    print(f"Отношение среднего к медиане: {mean_median_ratio:.4f}")
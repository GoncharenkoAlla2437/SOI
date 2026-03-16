import numpy as np
import pandas as pd
from pathlib import Path
from scipy.stats import norm, chi2

def confidence_intervals():

    # путь к Excel
    file_path = Path.home() / "Downloads" / "malaria.xlsx"
    df = pd.read_excel(file_path, sheet_name="norm")

    # берем числовые данные (второй столбец)
    x = df.iloc[:, 1].dropna().to_numpy()

    n = len(x)

    print("\n Интервальные оценки числовых характеристик данных\n")

    print("Объём выборки n =", n, "\n")

    # =====================
    # Среднее
    # =====================
    mean = np.mean(x)
    std = np.std(x, ddof=1)

    print("Выборочное среднее:")
    print("x̄ = (1/n) Σ xi")
    print("x̄ =", mean, "\n")

    print("Стандартное отклонение:")
    print("s = √( Σ(xi − x̄)² / (n − 1) )")
    print("s =", std, "\n")

    # квантиль нормального распределения
    z = norm.ppf(0.975)

    print("Квантиль стандартного нормального распределения:")
    print("z₀.₀₂₅ =", z, "\n")

    # доверительный интервал для среднего
    margin = z * std / np.sqrt(n)

    ci_mean_low = mean - margin
    ci_mean_high = mean + margin

    print("Доверительный интервал для математического ожидания:")
    print("x̄ ± z * s / √n")
    print("Граница ошибки =", margin)
    print("Интервал:")
    print("[", ci_mean_low, ",", ci_mean_high, "]\n")

    # =====================
    # Дисперсия
    # =====================
    var = np.var(x, ddof=1)

    print("Выборочная дисперсия:")
    print("S² =", var, "\n")

    chi2_low = chi2.ppf(0.025, n - 1)
    chi2_high = chi2.ppf(0.975, n - 1)

    print("Квантили распределения χ²:")
    print("χ²₀.₀₂₅ =", chi2_low)
    print("χ²₀.₉₇₅ =", chi2_high, "\n")

    ci_var_low = (n - 1) * var / chi2_high
    ci_var_high = (n - 1) * var / chi2_low

    print("Доверительный интервал для дисперсии:")
    print("[(n-1)S² / χ²₀.₉₇₅ ; (n-1)S² / χ²₀.₀₂₅]")
    print("[", ci_var_low, ",", ci_var_high, "]\n")

    # =====================
    # Стандартное отклонение
    # =====================
    ci_std_low = np.sqrt(ci_var_low)
    ci_std_high = np.sqrt(ci_var_high)

    print("Доверительный интервал для стандартного отклонения:")
    print("[√нижней границы дисперсии ; √верхней границы дисперсии]")
    print("[", ci_std_low, ",", ci_std_high, "]\n")

    # =====================
    # Медиана
    # =====================
    x_sorted = np.sort(x)

    k = int(np.floor(n / 2 - z * np.sqrt(n) / 2))

    median_low = x_sorted[k - 1]
    median_high = x_sorted[n - k]

    print("Доверительный интервал для медианы:")
    print("k =", k)
    print("Интервал:")
    print("[", median_low, ",", median_high, "]")

    print("\nИстинная медиана с вероятностью 95% лежит в этом интервале.")
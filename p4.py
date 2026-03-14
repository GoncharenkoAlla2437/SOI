import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
import pandas as pd
from scipy.stats import lognorm, chi2

from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import gaussian_kde


def gisto_plot_malaria():

    file_path = Path.home() / "Downloads" / "malaria.xlsx"
    df = pd.read_excel(file_path)

    plt.figure(figsize=(8,5))

    x = df.iloc[:, 1].dropna().to_numpy()
    x = x / 1_000_000

    bins = np.arange(0, x.max() + 1, 1)

    plt.hist(x, bins=bins, edgecolor="black")

    plt.title("Histogram of Malaria Cases")
    plt.xlabel("Malaria cases (millions)")
    plt.ylabel("Number of countries")

    plt.grid(axis="y")

    plt.show()

from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import gaussian_kde


def gisto_plot_malaria_KDE():
    file_path = Path.home() / "Downloads" / "malaria.xlsx"
    df = pd.read_excel(file_path)

    # числовые данные
    x = df.iloc[:, 1].dropna().to_numpy()

    # перевод в миллионы
    x_millions = x / 1_000_000

    plt.figure(figsize=(8, 5))

    # интервалы с шагом 1 млн
    bins = np.arange(0, x_millions.max() + 1, 1)

    # гистограмма (количество стран)
    counts, bins, _ = plt.hist(x_millions, bins=bins, edgecolor="black")

    # KDE
    kde = gaussian_kde(x_millions)
    x_kde = np.linspace(x_millions.min(), x_millions.max(), 500)

    # масштабирование KDE под количество стран
    kde_scaled = kde(x_kde) * len(x_millions) * (bins[1] - bins[0])

    plt.plot(x_kde, kde_scaled, color="red", linewidth=2)

    plt.xlabel("Malaria cases (millions)")
    plt.ylabel("Number of countries")
    plt.title("Histogram with KDE of malaria cases in African countries")

    # шаг делений по оси X = 1 млн
    plt.xticks(np.arange(0, x_millions.max() + 1, 1))

    plt.show()


def chi_square_lognormal_test():
    # Чтение данных из Excel
    df = pd.read_excel(Path.home() / "Downloads" / "malaria.xlsx")

    # Берём второй столбец как числовые данные
    x = df.iloc[:, 1].dropna().to_numpy()

    # Убираем нули и отрицательные значения, потому что lognormal определён только для x > 0
    x = x[x > 0]

    # Объём выборки
    n = len(x)

    # Число интервалов по формуле Стерджесса
    k = round(1 + np.log2(n))

    # Оценка параметров логнормального распределения
    log_x = np.log(x)
    mu = np.mean(log_x)
    sigma = np.std(log_x, ddof=1)

    # Границы интервалов по выборке
    bins = np.linspace(x.min(), x.max(), k + 1)

    # Наблюдаемые частоты
    observed, _ = np.histogram(x, bins=bins)

    # Теоретические вероятности по логнормальному распределению
    cdf_values = lognorm.cdf(bins, s=sigma, scale=np.exp(mu))
    expected_probs = np.diff(cdf_values)

    # Чтобы сумма вероятностей была ровно 1 с учётом округлений
    expected_probs = expected_probs / expected_probs.sum()

    # Теоретические частоты
    expected = n * expected_probs

    # Статистика хи-квадрат
    chi2_stat = np.sum((observed - expected) ** 2 / expected)

    # Число степеней свободы
    # m = 2 параметра: mu и sigma
    v = k - 1 - 2

    # Критическое значение
    alpha = 0.05
    chi2_crit = chi2.ppf(1 - alpha, v)

    # Вывод
    print("Проверка гипотезы о логнормальности распределения с использованием критерия χ² Пирсона\n")

    print("Объём выборки:")
    print(f"n = {n}\n")

    print("Определение числа интервалов (формула Стерджесса):")
    print("k = 1 + log2(n)")
    print(f"k = {k}\n")

    print("Оценка параметров логнормального распределения:")
    print(f"μ = mean(ln(x)) = {mu}")
    print(f"σ = std(ln(x)) = {sigma}\n")

    print("Наблюдаемые частоты (n_i):")
    print(observed, "\n")

    print("Теоретические вероятности (p_i):")
    print(expected_probs, "\n")

    print("Теоретические частоты (n * p_i):")
    print(expected, "\n")

    print("Вычисление статистики χ²:")
    print(f"χ² = {chi2_stat}\n")

    print("Число степеней свободы:")
    print(f"v = k − 1 − m = {v}\n")

    print("Критическое значение χ² при уровне значимости α = 0.05:")
    print(f"χ²_кр = {chi2_crit}\n")

    print("Сравнение статистик:")
    print(f"χ² наблюдаемое = {chi2_stat}")
    print(f"χ² критическое = {chi2_crit}\n")

    if chi2_stat > chi2_crit:
        print("Так как χ²набл > χ²кр, гипотеза H0 отвергается.")
        print("Следовательно, распределение не является логнормальным.")
    else:
        print("Так как χ²набл ≤ χ²кр, нет оснований отвергать гипотезу H0.")
        print("Следовательно, распределение можно считать логнормальным.")
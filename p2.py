import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import numpy as np

def plot_malaria():
    # путь к файлу
    file_path = Path.home() / "Downloads" / "malaria.xlsx"
    df = pd.read_excel(file_path)

    countries = df.iloc[:,0]
    values = df.iloc[:,1]

    # переводим значения в миллионы
    values_millions = values / 1_000_000

    plt.figure(figsize=(18,6))
    plt.bar(countries, values_millions, color='skyblue')

    plt.xlabel("Country", fontsize=14)
    plt.ylabel("Malaria cases (millions)", fontsize=14)
    plt.title("Malaria by country", fontsize=18)
    plt.xticks(rotation=90)

    # задаём шаг по оси Y
    max_value = int(values_millions.max()) + 1
    yticks = np.arange(0, max_value + 1, 1)  # шаг 1 миллион
    plt.yticks(yticks)

    plt.subplots_adjust(top=0.95, bottom=0.4)

    plt.show()
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import numpy as np

def plot_malaria():
    # путь к файлу
    file_path = Path.home() / "Downloads" / "malaria.xlsx"
    df = pd.read_excel(file_path, sheet_name="norm")

    countries = df.iloc[:,0]
    values = df.iloc[:,1]

    # переводим значения в миллионы

    plt.figure(figsize=(18,6))
    plt.bar(countries, values, color='skyblue')

    plt.xlabel("Country", fontsize=14)
    plt.ylabel("Malaria cases", fontsize=14)
    plt.title("Malaria by country", fontsize=18)
    plt.xticks(rotation=90)

    # задаём шаг по оси Y

    plt.subplots_adjust(top=0.95, bottom=0.4)

    plt.show()
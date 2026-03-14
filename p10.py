import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


def build_boxplot():

    # путь к Excel
    file_path = Path.home() / "Downloads" / "malaria.xlsx"
    df = pd.read_excel(file_path)

    # чтение данных
    df = pd.read_excel(file_path)

    # берём числовой столбец (количество случаев)
    data = df.iloc[:, 1]

    # построение boxplot
    plt.figure(figsize=(6, 6))

    plt.boxplot(
        data,
        vert=True,
        patch_artist=True,
        boxprops=dict(facecolor="lightblue"),
        medianprops=dict(color="red"),
    )

    plt.title("Boxplot of Malaria Cases")
    plt.ylabel("Malaria cases")

    plt.grid(axis="y")

    plt.show()
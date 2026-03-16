import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


def build_boxplot():
    file_path =  "malaria.xlsx"
    df = pd.read_excel(file_path, sheet_name="norm")

    data = df.iloc[:, 1]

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
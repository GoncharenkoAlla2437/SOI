from p6 import gisto_plot_malaria, gisto_plot_malaria_KDE, chi_square_lognormal_test
from p4 import plot_malaria
from p5 import basic_statistics
from p7 import confidence_intervals
from p10 import  build_boxplot
from p11 import analyze_distribution

def main():
    print('ПУНКТ 5')
    basic_statistics()
    print('\nПУНКТ 6')
    chi_square_lognormal_test()
    print('\nПУНКТ 7')
    confidence_intervals()
    print('\nПУНКТ 11')
    analyze_distribution()
    plot_malaria()
    gisto_plot_malaria()
    gisto_plot_malaria_KDE()
    build_boxplot()

if __name__ == "__main__":
    main()
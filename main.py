from p4 import gisto_plot_malaria, gisto_plot_malaria_KDE, chi_square_lognormal_test
from p2 import plot_malaria
from p3 import basic_statistics
from p5 import confidence_intervals
from p8 import  build_boxplot
from p9 import additional_calculations

def main():
    print('ПУНКТ 3.3')
    basic_statistics()
    print('\nПУНКТ 3.4')
    chi_square_lognormal_test()
    print('\nПУНКТ 3.5')
    confidence_intervals()
    print('\nПУНКТ 3.9')
    additional_calculations()
    plot_malaria()
    gisto_plot_malaria()
    gisto_plot_malaria_KDE()
    build_boxplot()

if __name__ == "__main__":
    main()
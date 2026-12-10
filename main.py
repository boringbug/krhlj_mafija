from scipy.special import gamma, jv
from numpy import pow, linspace, pi, sqrt, ceil
import matplotlib.pyplot as plt

def F(a, b, c, z, num_of_terms=1e4):
    total = 1.0          # k = 0 term
    term = 1.0
    for k in range(int(num_of_terms)):
        term *= (a + k) * (b + k) / ((c + k) * (k + 1)) * z
        total += term
    return total

def FF(a, b, c, z, num_of_terms=1e4):
    return F(a, b, c, z, num_of_terms=num_of_terms)/gamma(c)

def ferrer_first(mu, ni, x):
    return pow((1 + x)/(1 - x), mu/2) * FF(ni + 1, -ni, 1 - mu, (1 - x)/2)

def bessel_first(ni, z):
    return sqrt(pi/(2*z))*jv(ni+1/2, z)


def main():
    x = linspace(0.0, 10, 10000)

    l_list = []
    for n in range(1, 100):
        m = 6/5*n
        for j in range(1, 100):
            l_list.append(2*j + 6/5*n + 1)

    l_list = set(l_list)

    for l in l_list:
        print(f"Ploted {l}")
        plt.plot(x, bessel_first(l, x))

    plt.show()


#for n in range(1, 5):
#    m = 6/5*n
#    for j in range(ceil(3/5*n - 1/2), 5):
#        l = 2*j + 6/5*n + 1
#        plt.plot(x, ferrer_first(-m, l, x))
#
#plt.show()
#


if __name__ == "__main__":
    main()

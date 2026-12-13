from mpmath import mp, plot, besseljzero, besselj, sqrt, pi, legenp, sin, cos, quad
L = (21/5, 27/5, 31/5, 33/5) + tuple([m/5 for m in range(37, 50, 2)])

mp.dps = 2 #50
mp.pretty = True


def sferical_bessel_zero(l: float, i: int):
    return besseljzero(l+0.5, i)


def sferical_bessel(l: float, r: float):
    return sqrt(pi/(2*r))*besselj(l+0.5, r)


bessel_roots = {}

for l in L:
    bessel_roots[l] = [0]
    for i in range(1, 6):
        bessel_roots[l].append(sferical_bessel_zero(l, i))


def basis_function(indecies: tuple, x: tuple) -> float:
    i, j, n = indecies
    r, theta, phi = x
    m = 6/5*n
    l = 2*j + m + 1

    def radial_part(l, i, r):
        return sferical_bessel(l, bessel_roots[l][i]*r)

    def angular_part(l, m, phi, theta):
        return sin(m*phi)*legenp(l, -m, cos(theta))

    return radial_part(l, i, r)*angular_part(l, m, phi, theta)


def legendre_norm(l, m):
    P_squered = lambda x: legenp(l, -m, x)**2
    return quad(P_squered, [0, 1], error=False)


def normalization(indecies: tuple):
    i, j, n = indecies
    m = 6/5*n
    l = 2*j + m + 1

    return (5*pi/24
            * sferical_bessel(l+1, bessel_roots[l][i])**2
            * legendre_norm(l, m))


def alpha_coefficient(indecies: tuple, function):
    def integrand(r, theta, phi):
       return ( 
        r**2*sin(theta) *
        function(r, theta, phi) *
        basis_function(indecies, (r, theta, phi))
        )
        
    return quad(integrand, [0, 1], [0, 5*pi/6], [0, pi/2])/normalization(indecies)


#def alpha_coefficient(indecies: tuple, function):
#    radial_integral = quad(function)
#    return quad(f, [0.1, 1], [0.1, 5*pi/6], [0.1, pi/2])/normalization(indecies)


print("Started!")

index = (1, 1, 1)
f = lambda r, theta, phi: basis_function(index, (r, theta, phi))
print(alpha_coefficient((1, 1, 1), f))

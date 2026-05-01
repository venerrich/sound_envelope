import math
import matplotlib.pyplot as plt
import numpy as np


def forward_motion(n, a, b, c, f):
    alpha = [0] * n
    beta = [0] * n
    alpha[0] = -c[0] / b[0]
    beta[0] = f[0] / b[0]
    for i in range(1, n-1):
        alpha[i] = (-c[i])/(alpha[i-1]*a[i-1]+b[i])
        beta[i] = (f[i] - a[i-1]*beta[i-1])/(alpha[i-1]*a[i-1]+b[i])
    return alpha, beta


def backwards_motion(n, a, b, c, f, alpha, beta):
    y = [0] * n
    y[n-1] = (-a[n-2]*beta[n-2] + f[n-1])/(1+a[n-2]*alpha[n-2])
    for i in range(n-2, -1, -1):
        y[i] = alpha[i]*y[i+1] + beta[i]
    return y


def running_method(n, array_a, array_b, array_c, vector_b):
    array_alpha, array_beta = forward_motion(n, array_a, array_b, array_c, vector_b)
    vector_y = backwards_motion(n, array_a, array_b, array_c, vector_b, array_alpha, array_beta)
    return (vector_y)


def calc_coordinates(x, h):
    N = 16
    y = (np.sin(2 * np.pi * 50 * ((N % 3) + 1) * x) +
              np.sin(2 * np.pi * 120 * ((N % 5) + 1) * x) +
              np.sin(2 * np.pi * 30 * ((N % 7) + 1) * x) +
              ((N % 3) + 1) * np.random.randn(len(x)))
    return y


def count_h(x):
    h = []
    for i in range(1, len(x)):
        h.append(x[i]-x[i-1])
    return h


def count_f(n, y, h):
    f = list()
    for i in range(1, n):
        f.append(3 * ((y[i+1] - y[i])/h[i] - (y[i] - y[i-1])/h[i-1]))
    return f


def count_coefficients(n, f, c, h):
    a = f[:-1]
    d = [(c[i+1] - c[i])/(3*h[i]) for i in range(n)]
    b = [(f[i+1]-f[i])/h[i] - h[i] * (2 * c[i] + c[i+1])/3 for i in range(n)]
    return a, b, d


def find_extremum(x, y, comparator):
    x_res = []
    y_res = []
    if comparator(y[0], y[1]):
        x_res.append(x[0])
        y_res.append(y[0])
    for i in range(1, len(x)-1):
        if comparator(y[i], y[i-1]) and comparator(y[i], y[i+1]):
            x_res.append(x[i])
            y_res.append(y[i])
    if comparator(y[-1], y[-2]):
        x_res.append(x[-1])
        y_res.append(y[-1])

    return x_res, y_res


def count_arrays_for_graph(x, a, b, c, d):
    array_x = list()
    array_y = list()
    for i in range(len(x)-1):
        x_i = np.linspace(x[i], x[i+1], 100)
        dx = x_i - x[i]
        y_i = a[i] + b[i] * dx + c[i] * dx**2 + d[i] * dx**3
        array_x.extend(x_i)
        array_y.extend(y_i)
    return array_x, array_y


def graph(x, y, x_for_upper_envelope, y_for_upper_envelope,
          x_for_lower_envelope, y_for_lower_envelope, x_for_middle_envelope, y_for_middle_envelope):
    plt.plot(x, y)
    max_color = 'purple'
    plt.plot(x_for_upper_envelope, y_for_upper_envelope, color=max_color)
    min_color = 'red'
    plt.plot(x_for_lower_envelope, y_for_lower_envelope, color=min_color)
    middle_color = 'green'
    plt.plot(x_for_middle_envelope, y_for_middle_envelope, color=middle_color)
    plt.tight_layout()
    plt.show()

def find_y_for_middle_envelope(x, x_envelope, a, b, c, d):
    y_values = []
    for value in x:
        if value <= x_envelope[0]:
            j = 0
        elif value >= x_envelope[-1]:
            j = len(x_envelope) - 2
        else:
            for j in range(len(x_envelope) - 1):
                if x_envelope[j] <= value <= x_envelope[j+1]:
                    break
        dx = value - x_envelope[j]
        y = a[j] + b[j] * dx + c[j] * dx ** 2 + d[j] * dx ** 3
        y_values.append(y)
    return y_values


def count_y_middle(y_upper, y_lower):
    y_middle = list()
    for i in range(len(y_upper)):
        y_middle.append((y_upper[i]+y_lower[i])/2)
    return y_middle


def main():
    h = 0.001
    x = np.arange(0, 0.511, h)
    y = calc_coordinates(x, h)

    x_max, y_max = find_extremum(x, y, lambda l, r: l > r)
    h_max = count_h(x_max)
    n_max = len(x_max) - 1

    lower_diagonal_max = [h_max[i] for i in range(n_max - 1)]
    main_diagonal_max = [2 * (h_max[i]+h_max[i + 1]) for i in range(n_max - 1)]
    upper_diagonal_max = [h_max[i+1] for i in range(n_max - 1)]

    vector_f_max = count_f(n_max, y_max, h_max)
    c_internal_max = running_method(n_max - 1, lower_diagonal_max, main_diagonal_max, upper_diagonal_max, vector_f_max)
    c_max = [0] + c_internal_max + [0]
    a_max, b_max, d_max = count_coefficients(n_max, y_max, c_max, h_max)

    x_min, y_min = find_extremum(x, y, lambda l, r: l < r)
    h_min = count_h(x_min)
    n_min = len(x_min) - 1

    lower_diagonal_min = [h_min[i] for i in range(n_min - 1)]
    main_diagonal_min = [2 * (h_min[i]+h_min[i + 1]) for i in range(n_min - 1)]
    upper_diagonal_min = [h_min[i+1] for i in range(n_min - 1)]

    vector_f_min = count_f(n_min, y_min, h_min)
    c_internal_min = running_method(n_min - 1, lower_diagonal_min, main_diagonal_min, upper_diagonal_min, vector_f_min)
    c_min = [0] + c_internal_min + [0]
    a_min, b_min, d_min = count_coefficients(n_min, y_min, c_min, h_min)

    x_for_upper_envelope, y_for_upper_envelope = count_arrays_for_graph(x_max, a_max, b_max, c_max, d_max)
    x_for_lower_envelope, y_for_lower_envelope = count_arrays_for_graph(x_min, a_min, b_min, c_min, d_min)

    x_middle = np.arange(0, 0.511, h)
    y_upper = find_y_for_middle_envelope(x_middle, x_max, a_max, b_max, c_max, d_max)
    y_lower = find_y_for_middle_envelope(x_middle, x_min, a_min, b_min, c_min, d_min)
    y_middle = count_y_middle(y_upper, y_lower)

    h_middle = count_h(x_middle)
    n_middle = len(x_middle) - 1

    lower_diagonal_middle = [h_middle[i] for i in range(n_middle - 1)]
    main_diagonal_middle = [2 * (h_middle[i]+h_middle[i+1]) for i in range(n_middle - 1)]
    upper_diagonal_middle = [h_middle[i+1] for i in range(n_middle - 1)]

    vector_f_middle = count_f(n_middle, y_middle, h_middle)
    c_internal_middle = running_method(n_middle - 1, lower_diagonal_middle, main_diagonal_middle, upper_diagonal_middle, vector_f_middle)
    c_middle = [0] + c_internal_middle + [0]
    a_middle, b_middle, d_middle = count_coefficients(n_middle, y_middle, c_middle, h_middle)

    x_for_middle_envelope, y_for_middle_envelope = count_arrays_for_graph(x_middle, a_middle, b_middle, c_middle, d_middle)

    graph(x, y, x_for_upper_envelope, y_for_upper_envelope, x_for_lower_envelope, y_for_lower_envelope, x_for_middle_envelope, y_for_middle_envelope)

main()

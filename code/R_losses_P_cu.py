from Psi_I import *

# Шаг 8: Радиус обмотки R и аналитические потери в меди P_cu
R = np.sqrt(I1_approx / (j0 * np.pi * (1 + gamma / 2)))
# Аналитический интеграл:
# P_cu = rho_cu * L * 2*pi * j0^2 * R^2 * (1/2 + gamma/2 + gamma^2/6)
#      = rho_cu * L * pi * j0^2 * R^2 * (1 + gamma + gamma^2/3)
P_cu_an = rho_cu * L * np.pi * (j0**2) * (R**2) * (1 + gamma + (gamma**2) / 3)

# Шаг 9: Численные потери в меди по сетке (цилиндрические координаты)
dr = R / nr
dphi = 2 * np.pi / nphi
dz = L / nz
r_c = (np.arange(nr) + 0.5) * dr
j_r = j0 * (1 + gamma * (r_c / R) ** 2)
# Суммирование по r, phi, z (объём ячейки dV = r_i * dr * dphi * dz)
P_cu_num = np.sum(rho_cu * (j_r**2) * r_c * dr) * (nphi * dphi) * (nz * dz)

if __name__ == "__main__":
    print("ШАГ 8-9: ОБМОТКА И ПОТЕРИ В МЕДИ")
    print(f"R_calc = {R:.6f} м (табл. для проверки: 0.000282 м)")
    print(f"P_cu_an  = {P_cu_an:.6f} Вт")
    print(
        f"P_cu_num = {P_cu_num:.6f} Вт (отн. расх. = {abs(P_cu_num - P_cu_an)/P_cu_an*100:.4f}%)"
    )

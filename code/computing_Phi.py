from data import *
from computing_H import *
from first_part_val import *

Phi_m_an = B0m_from_U1 * a * b * (1 + alpha / 2 + beta / 2)

# Метод трапеций / прямоугольников
x = np.linspace(0, a, nx)
y = np.linspace(0, b, ny)
dx = a / (nx - 1)
dy = b / (ny - 1)
dS = dx * dy
X, Y = np.meshgrid(x, y, indexing="ij")
Bm_xy = B0m_from_U1 * (1 + alpha * X / a + beta * Y / b)

# По формуле из методички (сумма по всем узлам):
Phi_m_num_rect_all = np.sum(Bm_xy) * dS
# Метод трапеций (2D) - точный для линейной функции:
Phi_m_num_trapz = np.trapezoid(np.trapezoid(Bm_xy, y, axis=1), x, axis=0)
# Метод средних прямоугольников (ячейки):
xc = (np.arange(nx - 1) + 0.5) * dx
yc = (np.arange(ny - 1) + 0.5) * dy
XC, YC = np.meshgrid(xc, yc, indexing="ij")
Bm_mid = B0m_from_U1 * (1 + alpha * XC / a + beta * YC / b)
Phi_m_num_mid = np.sum(Bm_mid) * dS

if __name__ == "__main__":
    print("ШАГ 4-5: МАГНИТНЫЙ ПОТОК")
    print(f"Phi_m_an      = {Phi_m_an:.8e} Вб")
    print(
        f"Phi_m_num_all = {Phi_m_num_rect_all:.8e} Вб (отн. расх. = {abs(Phi_m_num_rect_all - Phi_m_an)/Phi_m_an*100:.4f}%)"
    )
    print(
        f"Phi_m_num_mid = {Phi_m_num_mid:.8e} Вб (отн. расх. = {abs(Phi_m_num_mid - Phi_m_an)/Phi_m_an*100:.4e}%)"
    )
    print(
        f"Phi_m_trapz   = {Phi_m_num_trapz:.8e} Вб (отн. расх. = {abs(Phi_m_num_trapz - Phi_m_an)/Phi_m_an*100:.4e}%)"
    )

from R_losses_P_cu import *

p_h = f * w_h
# Аналитические потери в стали при однородном поле Bm = B0m
p_ec_an = (np.pi**2 * f**2 * B0m_from_U1**2 * d**2) / (6 * rho_fe)
P_h_an = p_h * V_fe
P_ec_an = p_ec_an * V_fe
P_fe_an = P_h_an + P_ec_an

# Численные потери в стали на сетке nx x ny x nfe (с учётом неоднородности Bm(x,y))
dz_fe = l_fe / nfe
p_ec_mid = (np.pi**2 * f**2 * Bm_mid**2 * d**2) / (6 * rho_fe)
P_h_num = p_h * (nx - 1) * (ny - 1) * nfe * (dx * dy * dz_fe)
P_ec_num = np.sum(p_ec_mid) * dS * (nfe * dz_fe)
P_fe_num = P_h_num + P_ec_num

# Аналитический интеграл p_ec с учётом неоднородности Bm(x,y) = B0m(1+alpha*x/a+beta*y/b)
# int_0^1 int_0^1 (1 + alpha*u + beta*v)^2 du dv = 1 + alpha + beta + alpha^2/3 + beta^2/3 + alpha*beta/2
coeff_inhom = 1 + alpha + beta + alpha**2 / 3 + beta**2 / 3 + alpha * beta / 2
P_ec_an_inhom = P_ec_an * coeff_inhom
P_fe_an_inhom = P_h_an + P_ec_an_inhom


if __name__ == "__main__":
    print("ШАГ 10: ПОТЕРИ В СТАЛИ")
    print(f"p_h = f * w_h = {p_h:.4f} Вт/м^3")
    print(f"p_ec_an (однородн., Bm=B0m) = {p_ec_an:.4f} Вт/м^3")
    print(f"P_h_an = {P_h_an:.6f} Вт, P_ec_an = {P_ec_an:.6f} Вт")
    print(f"P_fe_an (однородн.) = {P_fe_an:.6f} Вт")
    print(f"P_fe_an (с неоднородн., коэфф.={coeff_inhom:.6f}) = {P_fe_an_inhom:.6f} Вт")
    print(
        f"P_fe_num (по сетке {nx-1}x{ny-1}x{nfe}) = {P_fe_num:.6f} Вт (P_ec_num={P_ec_num:.6f} Вт)"
    )
    print(
        f"Отн. расх. P_fe_num vs P_fe_an(однородн.) = {abs(P_fe_num - P_fe_an)/P_fe_an*100:.4f}%"
    )
    print(
        f"Отн. расх. P_fe_num vs P_fe_an(неоднородн.) = {abs(P_fe_num - P_fe_an_inhom)/P_fe_an_inhom*100:.4f}%"
    )

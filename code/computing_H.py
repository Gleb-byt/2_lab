from data import *
from first_part_val import *

# В заданной таблице B_tab до 1.58 Тл, проверим B0m_from_U1
H_work_mu_eff = B0m_from_U1 / mu_eff
H_work_tab = (
    float(H_from_B(B0m_from_U1))
    if B0m_from_U1 <= B_tab.max()
    else float(H_from_B(B_tab.max()))
)

# Контурный интеграл в однородном приближении: oint H * dl = H * l_fe
oint_H_dl_mu_eff = H_work_mu_eff * l_fe
oint_H_dl_tab = H_work_tab * l_fe


if __name__ == "__main__":
    print("=== ГЕОМЕТРИЯ И БАЗОВЫЕ ПАРАМЕТРЫ ===")
    print(f"S_fe = {S_fe:.6e} м^2")
    print(f"V_fe = {V_fe:.6e} м^3")
    print(f"L = N1 * l = {L:.4f} м")
    print(f"I1_approx = N2*I2/N1 = {I1_approx:.6f} А")
    print(f"Phi_m (из U1≈E1=4.44*f*N1*Phi_m) = {Phi_m_from_U1:.6e} Вб")
    print(
        f"B0m (с учётом (1+alpha/2+beta/2)={1+alpha/2+beta/2:.4f}) = {B0m_from_U1:.6f} Тл"
    )
    print(f"B0m_uniform (без учёта alpha,beta) = {Phi_m_from_U1/S_fe:.6f} Тл")
    print(
        f"H_work (через mu_eff=1450*mu0) = {H_work_mu_eff:.4f} А/м, oint H*dl = {oint_H_dl_mu_eff:.4f} А"
    )
    print(
        f"H_work (интерполяция по табл. 3413 при B={B0m_from_U1:.4f} Тл) = {H_work_tab:.4f} А/м, oint H*dl = {oint_H_dl_tab:.4f} А"
    )

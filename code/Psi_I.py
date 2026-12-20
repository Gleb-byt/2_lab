from computing_Phi import *

# Шаг 6: Потокосцепление и ЭДС
Psi = N1 * Phi_m_an
E1 = 4.44 * f * N1 * Phi_m_an
E2 = 4.44 * f * N2 * Phi_m_an

if __name__ == "__main__":

    print("\n=== ШАГ 6: ПОТОКОСЦЕПЛЕНИЕ И ЭДС ===")
    print(f"Psi = N1 * Phi_m = {Psi:.6f} Вб")
    print(f"E1  = {E1:.4f} В (сравнение с U1 = {U1:.1f} В)")
    print(
        f"E2  = {E2:.4f} В (сравнение с U2 = {U2:.1f} В, расх. = {(E2-U2)/U2*100:.2f}%)"
    )

# Шаг 7: Уточнённый ток первичной обмотки
I1_ref_mu = (oint_H_dl_mu_eff + N2 * I2) / N1
I1_ref_tab = (oint_H_dl_tab + N2 * I2) / N1

if __name__ == "__main__":
    print("\n=== ШАГ 7: УТОЧНЕНИЕ ТОКА I1 ===")
    print(f"I1_approx    = {I1_approx:.6f} А")
    print(
        f"I1_ref (mu)  = {I1_ref_mu:.6f} А (ΔI1 = {I1_ref_mu - I1_approx:.6f} А, {(I1_ref_mu - I1_approx)/I1_approx*100:.2f}%)"
    )
    print(
        f"I1_ref (tab) = {I1_ref_tab:.6f} А (ΔI1 = {I1_ref_tab - I1_approx:.6f} А, {(I1_ref_tab - I1_approx)/I1_approx*100:.2f}%)"
    )

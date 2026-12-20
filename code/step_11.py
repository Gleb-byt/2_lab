from losses_P_fe import *

P2 = U2 * I2
P_loss = P_cu_an + P_fe_num
P1 = P2 + P_loss
eta = P2 / P1


if __name__ == "__main__":
    print("\n=== ШАГ 11: БАЛАНС МОЩНОСТЕЙ И КПД ===")
    print(f"P2 = U2 * I2 = {P2:.4f} Вт")
    print(f"P_cu = {P_cu_an:.4f} Вт")
    print(f"P_fe = {P_fe_num:.4f} Вт")
    print(f"P_loss = P_cu + P_fe = {P_loss:.4f} Вт")
    print(f"P1 = P2 + P_loss = {P1:.4f} Вт")
    print(f"eta = P2 / P1 = {eta:.6f} ({eta*100:.2f}%)")

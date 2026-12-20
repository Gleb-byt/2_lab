from data import *

S_fe = a * b
V_fe = a * b * l_fe

I1_approx = N2 * I2 / N1

Phi_m_from_U1 = U1 / (4.44 * f * N1)
B0m_from_U1 = Phi_m_from_U1 / (S_fe * (1 + alpha / 2 + beta / 2))

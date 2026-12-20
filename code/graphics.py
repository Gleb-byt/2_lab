from step_11 import *
from pathlib import Path
import pathlib
import os

print(Path(__file__).resolve().parent.parent)

out_dir = Path(Path(__file__).resolve().parent.parent, "graphics")


# График 1: Тепловая карта распределения Bm(x, y) по сечению сердечника
fig, ax = plt.subplots(figsize=(7, 5), dpi=150)
cf = ax.contourf(X * 1000, Y * 1000, Bm_xy, levels=20, cmap="viridis")
cs = ax.contour(
    X * 1000, Y * 1000, Bm_xy, levels=8, colors="white", linewidths=0.7, alpha=0.8
)
ax.clabel(cs, inline=True, fontsize=8, fmt="%.3f Тл")
# Наложение редкой сетки для читаемости
ax.set_xticks(np.linspace(0, a * 1000, 7))
ax.set_yticks(np.linspace(0, b * 1000, 5))
ax.grid(color="white", linestyle=":", linewidth=0.5, alpha=0.45)
cbar = fig.colorbar(cf, ax=ax)
cbar.set_label("$B_m(x, y)$, Тл")
ax.set_xlabel("$x$, мм")
ax.set_ylabel("$y$, мм")
B_avg = np.mean(Bm_mid)
ax.set_title(
    f"Распределение $B_m(x, y)$ в сечении сердечника (вар. 5)\n$B_{{0m}}={B0m_from_U1:.3f}$ Тл, среднее={B_avg:.3f} Тл, откл. от +{0:.1f}% до +{(alpha+beta)*100:.1f}%"
)
fig.tight_layout()
fig.savefig(f"{out_dir}/fig1_field_distribution.png")
plt.close(fig)

# График 2: Сходимость численного интеграла (порядок O(h^2))
# Для линейной Bm(x,y) правило средних прямоугольников точно, поэтому для демонстрации O(h^2)
# строим сходимость P_cu,num (нелинейная функция r^5) + проверку для нелинейной Bm (из вопр. стр. 8)
ns = np.array([10, 20, 40, 80, 160, 320])
errs_Pcu = []
vals_Pcu = []
for n_val in ns:
    dr_t = R / n_val
    rc_t = (np.arange(n_val) + 0.5) * dr_t
    jr_t = j0 * (1 + gamma * (rc_t / R) ** 2)
    val = np.sum(rho_cu * (jr_t**2) * rc_t * dr_t) * (2 * np.pi) * L
    vals_Pcu.append(val)
    errs_Pcu.append(abs(val - P_cu_an) / P_cu_an)

errs_Pcu = np.array(errs_Pcu)
# Линия эталонного наклона O(n^-2) = O(h^2)
ref_line = errs_Pcu[0] * (ns[0] / ns) ** 2

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.5), dpi=150)
ax1.plot(ns, vals_Pcu, "o-", label="$P_{cu,\\mathrm{num}}(n_r)$")
ax1.axhline(P_cu_an, color="red", linestyle="--", label=f"Аналитика: {P_cu_an:.5f} Вт")
ax1.set_xlabel("Число узлов $n_r$")
ax1.set_ylabel("$P_{cu}$, Вт")
ax1.set_title("Сходимость $P_{cu,\\mathrm{num}}$ к аналитике")
ax1.grid(True, alpha=0.3)
ax1.legend()

ax2.loglog(ns, errs_Pcu, "o-", label="Отн. погрешность $P_{cu,\\mathrm{num}}$")
ax2.loglog(ns, ref_line, "k--", label="Эталон $O(h^2) = O(n_r^{-2})$")
ax2.set_xlabel("Число узлов $n_r$ (log)")
ax2.set_ylabel("Относительная погрешность (log)")
ax2.set_title("Порядок сходимости в log-log масштабе")
ax2.grid(True, which="both", alpha=0.3)
ax2.legend()
fig.tight_layout()
fig.savefig(f"{out_dir}/fig2_convergence.png")
plt.close(fig)

# График 3: Столбчатая диаграмма составляющих потерь
labels_loss = ["$P_{cu}$ (медь)", "$P_h$ (гистерезис)", "$P_{ec}$ (вихревые токи)"]
values_loss = [P_cu_an, P_h_num, P_ec_num]
pct_loss = [v / P_loss * 100 for v in values_loss]
colors_loss = ["#d95f02", "#7570b3", "#1b9e77"]

fig, ax = plt.subplots(figsize=(7, 4.5), dpi=150)
bars = ax.bar(labels_loss, values_loss, color=colors_loss, width=0.55)
for bar, val, pct in zip(bars, values_loss, pct_loss):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        val + max(values_loss) * 0.02,
        f"{val:.3f} Вт\n({pct:.1f}%)",
        ha="center",
        va="bottom",
        fontsize=9,
    )
ax.set_ylabel("Потери, Вт")
ax.set_ylim(0, max(values_loss) * 1.22)
ax.set_title(
    f"Составляющие потерь трансформатора (всего $P_{{\\mathrm{{пот}}}} = {P_loss:.3f}$ Вт)"
)
ax.grid(axis="y", alpha=0.3)
fig.tight_layout()
fig.savefig(f"{out_dir}/fig3_losses.png")
plt.close(fig)

# График 4: Баланс мощностей и зависимость КПД от тока нагрузки I2
I2_arr = np.linspace(0.5, 6.0, 40)
I1_arr = N2 * I2_arr / N1
P2_arr = U2 * I2_arr
# При фиксированном проводе R потери в меди пропорциональны I1^2
Pcu_arr = P_cu_an * (I1_arr / I1_approx) ** 2
P1_arr = P2_arr + Pcu_arr + P_fe_num
eta_arr = P2_arr / P1_arr * 100

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.5), dpi=150)
ax1.bar(
    ["$P_1$ (вход)", "$P_2 + P_{cu} + P_{fe}$"],
    [P1, P2],
    color=["#2b83ba", "#abdda4"],
    width=0.5,
    label="$P_2$ (выход)",
)
ax1.bar(
    ["$P_2 + P_{cu} + P_{fe}$"],
    [P_cu_an],
    bottom=[P2],
    color=["#d95f02"],
    width=0.5,
    label="$P_{cu}$",
)
ax1.bar(
    ["$P_2 + P_{cu} + P_{fe}$"],
    [P_fe_num],
    bottom=[P2 + P_cu_an],
    color=["#7570b3"],
    width=0.5,
    label="$P_{fe}$",
)
ax1.text(0, P1 + 2, f"{P1:.2f} Вт", ha="center", va="bottom", fontsize=9)
ax1.text(
    1,
    P1 + 2,
    f"{P2:.2f}+{P_cu_an:.2f}+{P_fe_num:.2f}\n={P1:.2f} Вт",
    ha="center",
    va="bottom",
    fontsize=8.5,
)
ax1.set_ylim(0, P1 * 1.18)
ax1.set_ylabel("Мощность, Вт")
ax1.set_title(f"Баланс мощностей ($\\eta = {eta*100:.2f}\\%$)")
ax1.grid(axis="y", alpha=0.3)
ax1.legend(loc="lower right")

ax2.plot(I2_arr, eta_arr, "-", color="#2b83ba", linewidth=2, label="$\\eta(I_2)$")
ax2.scatter(
    [I2],
    [eta * 100],
    color="red",
    zorder=5,
    label=f"Рабочая точка ($I_2={I2}$ А, $\\eta={eta*100:.2f}\\%$)",
)
ax2.set_xlabel("Ток нагрузки $I_2$, А")
ax2.set_ylabel("КПД $\\eta$, %")
ax2.set_title("Зависимость КПД от тока нагрузки $I_2$")
ax2.grid(True, alpha=0.3)
ax2.legend()
fig.tight_layout()
fig.savefig(f"{out_dir}/fig4_efficiency_balance.png")
plt.close(fig)


names = os.listdir(out_dir)
print(names)

# %% [markdown]
# # MMM Adstock Demo
# %%
from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = "IPAGothic"
plt.rcParams["axes.unicode_minus"] = False


# 幾何学的減衰関数
def geometric_decay_func(alpha: float, L: int) -> np.ndarray:
    return alpha ** np.arange(L)


# 遅延Adstock関数
def delayed_adstock_func(alpha: float, theta: float, L: int) -> np.ndarray:
    return alpha ** ((np.arange(L) - theta) ** 2)


# %%
# adstock関数の定義
L = 8

weight_scenarios = {
    "geo_0.2": geometric_decay_func(0.2, L),
    "geo_0.8": geometric_decay_func(0.8, L),
    "delay_0.8_θ2": delayed_adstock_func(0.8, 2, L),
    "delay_0.8_θ4": delayed_adstock_func(0.8, 4, L),
    "delay_0.5_θ2": delayed_adstock_func(0.5, 2, L),
}

# 重みの可視化
fig, ax = plt.subplots(figsize=(8, 5))

for name, w in weight_scenarios.items():
    ax.plot(w, marker="o", label=name)

ax.set_title("経過期間に応じた広告効果の減衰")
ax.set_xlabel("経過期間(l)")
ax.set_ylabel("効果の残存度(weight)")
ax.legend()
plt.show()


# %%
# Adstock変換
def adstock_transform(media_spend: np.ndarray, weights: np.ndarray) -> np.ndarray:
    # 重みの合計（分母）
    total_weight = weights.sum()

    # 最終的な値を貯める配列（最初はすべて0）
    adstock_values = np.zeros(len(media_spend), dtype=float)

    for time_period in range(len(media_spend)):
        weighted_effect = 0.0

        for lag, weight in enumerate(weights):
            # 数式の x_{t-l} に対応する、参照元の広告支出インデックス
            source_index = time_period - lag

            # 時系列の先頭では t-l が負になるため、存在する過去データだけを利用
            if source_index >= 0:
                lagged_spend = media_spend[source_index]
                weighted_effect += weight * lagged_spend

        adstock_values[time_period] = weighted_effect / total_weight
    return adstock_values


# %%
# 広告出稿量
media_spend = np.array([10, 25, 20, 80, 50, 10, 0, 40, 40, 70, 30, 100], dtype=float)


# 数値確認
for name, weights in weight_scenarios.items():
    adstocked = adstock_transform(media_spend, weights)
    print(f"[{name}] weights: {np.round(weights, 2)}")
    print(f"  Adstock(first 3): {np.round(adstocked[:3], 2)}\n")


# %%
# 時期別の寄与度可視化
target_name = "geo_0.8"
w = weight_scenarios[target_name]
total_w = w.sum()
time_idx = np.arange(len(media_spend))

plt.figure(figsize=(12, 6))
bottom = np.zeros(len(media_spend))

# ラグ0からL-1まで積み上げ
colors = [
    "#4C72B0",  # 青（当期）
    "#E41A1C",  # 赤
    "#FF7F00",  # オレンジ
    "#FFD92F",  # 黄色
    "#4DAF4A",  # 緑
    "#984EA3",  # 紫
    "#A65628",  # 茶色
    "#999999",  # グレー
]
for lag in range(len(w)):
    # データをラグ分ずらして重みを適用
    contribution = np.zeros_like(media_spend)
    if lag == 0:
        contribution = (media_spend * w[lag]) / total_w
    else:
        contribution[lag:] = (media_spend[:-lag] * w[lag]) / total_w

    label = "当期の影響" if lag == 0 else f"{lag}期前の残存効果"
    plt.bar(
        time_idx,
        contribution,
        bottom=bottom,
        label=label,
        color=colors[lag % len(colors)],
    )
    bottom += contribution

# 合計値を表示
for i, val in enumerate(bottom):
    plt.text(i, val, f"{val:.1f}", ha="center", va="bottom", fontsize=9)

plt.title("Adstock変換後の値の分解：当期の影響と過去からの残存効果")
plt.xlabel("時期")
plt.ylabel("Adstock変換後の値")
plt.legend(ncol=2)
plt.grid(axis="y", alpha=0.3)
plt.show()

# %%

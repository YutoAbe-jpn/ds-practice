# %% [markdown]
# # MMM Hill Function Demo
#
# このスクリプトでは、MMM（Marketing Mix Modeling）で使われる
# Hill 関数の挙動を可視化します。
#
# Hill 関数は、広告支出が増えるほど効果も増加する一方で、
# 一定以上の支出では効果の伸びが徐々に鈍くなる
# 「飽和効果」を表現するために使われます。
#
# VS Code の Python Interactive Window で順番に実行できるように、
# notebook 風の `# %%` セルで構成しています。

# %%
from __future__ import annotations

import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "IPAGothic"
plt.rcParams["axes.unicode_minus"] = False

# %% [markdown]
# ## Hill 関数の定義
#
# 今回は、Hill 関数を次の形で定義します。
#
# \[
# y = \frac{x^S}{x^S + K^S}
# \]
#
# ここで、各記号の意味は次の通りです。
#
# - `x`：広告支出
# - `K`：半飽和定数。効果が 50% に達する支出水準
# - `S`：形状パラメータ。曲線の立ち上がり方を決める値
#
# `K` が大きいほど、効果が出るまでにより多くの広告支出が必要になります。
# 一方で、`S` が大きいほど、ある支出水準を超えた後に急激に効果が立ち上がります。


# %%
def hill_function(
    spend: float,
    half_saturation: float,
    slope: float,
) -> float:
    if spend <= 0:
        return 0.0

    return (spend**slope) / (spend**slope + half_saturation**slope)


# %% [markdown]
# ## 描画用データの作成
#
# `build_curve` 関数では、0 から `max_spend` までの広告支出を等間隔に分割し、
# 各支出水準に対する Hill 関数の値を計算します。
#
# 戻り値は、グラフ描画に使いやすいように、
# 横軸用の `spends` と縦軸用の `responses` の組で返します。


# %%
def build_curve(
    half_saturation: float,
    slope: float,
    max_spend: float = 100.0,
    points: int = 300,
) -> tuple[list[float], list[float]]:
    spends = [max_spend * i / (points - 1) for i in range(points)]
    responses = [
        hill_function(
            spend=spend,
            half_saturation=half_saturation,
            slope=slope,
        )
        for spend in spends
    ]
    return spends, responses


# %% [markdown]
# ## `half_saturation` の比較
#
# まず、`slope` を固定したまま `half_saturation` を変化させます。
#
# `half_saturation` は、効果が 50% に達する支出水準を表します。
# そのため、この値が大きいほど、同じ広告支出でも効果は小さくなり、
# 曲線の立ち上がりは右側へ移動します。

# %%
plt.figure(figsize=(7, 5))

for half_saturation in [20.0, 40.0, 60.0, 80.0, 100.0]:
    spends, responses = build_curve(half_saturation=half_saturation, slope=1.5)
    plt.plot(spends, responses, label=f"K(半飽和点)={half_saturation:.0f}")

plt.axvline(50.0, color="gray", linestyle="--", linewidth=1)
plt.axhline(0.5, color="gray", linestyle="--", linewidth=1)
plt.title("K(半飽和点)の比較")
plt.xlabel("広告出稿量")
plt.ylabel("効果量")
plt.ylim(0, 1.05)
plt.grid(alpha=0.3)
plt.legend()
plt.show()


# %% [markdown]
# ## `slope` の比較
#
# 次に、`half_saturation` を固定したまま `slope` を変化させます。
#
# `slope` は、Hill 関数の曲線の形状を決めるパラメータです。
#
# - `slope < 1`：初期から効果が出やすく、その後ゆるやかに飽和する
# - `slope = 1`：なだらかに増加する
# - `slope > 1`：一定の支出水準を超えた後に急激に効果が立ち上がる
#
# なお、`half_saturation` を 40.0 に固定しているため、
# どの曲線も spend = 40 のとき response = 0.5 になります。

# %%
plt.figure(figsize=(7, 5))

for slope in [0.4, 0.8, 1.5, 3.0, 6.0, 12.0]:
    spends, responses = build_curve(half_saturation=40.0, slope=slope)
    plt.plot(spends, responses, label=f"S(勾配)={slope}")

plt.axvline(50.0, color="gray", linestyle="--", linewidth=1)
plt.axhline(0.5, color="gray", linestyle="--", linewidth=1)
plt.title("S(勾配)の比較")
plt.xlabel("広告出稿量")
plt.ylabel("効果量")
plt.ylim(0, 1.05)
plt.grid(alpha=0.3)
plt.legend()
plt.show()

# %%

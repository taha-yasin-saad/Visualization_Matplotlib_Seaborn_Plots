"""
QUIZ SOLUTION (Python)

Notes:
- Uses Matplotlib for all 3D plots (mpl_toolkits.mplot3d).
- Uses Seaborn ONLY for violin plot + heatmap (as requested).
- seaborn.load_dataset() may require internet. This script:
  1) tries sns.load_dataset(...)
  2) falls back to local CSV files: tips.csv and flights.csv (if available).
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # registers 3D projection
import seaborn as sns

sns.set_theme(style="whitegrid")


# -----------------------------
# Helper: load seaborn datasets
# -----------------------------
def load_dataset_safe(name: str) -> pd.DataFrame:
    """
    Try seaborn's online dataset, otherwise fall back to local CSV.
    Expected local file names: tips.csv, flights.csv
    """
    try:
        return sns.load_dataset(name)
    except Exception as e:
        print(f"[WARN] sns.load_dataset('{name}') failed (likely no internet).")
        print(f"       Error: {e}")
        local_file = f"{name}.csv"
        print(f"[INFO] Trying local file: {local_file}")
        return pd.read_csv(local_file)


# =========================
# Q1. 3D setup and debugging
# =========================
print("\n=========================")
print("Q1. 3D setup and debugging")
print("=========================\n")

# Minimal code to create a 3D axis
fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")

print("Explanation (2–3 lines):")
print("- fig.add_subplot(111, ...) creates a single subplot in a 1x1 grid (the only axes in the figure).")
print("- projection='3d' makes the axes a 3D axes so Matplotlib can render 3D plots like surfaces and scatters.\n")

# Debugged code (fixed exact error: X2/Y2 -> X**2 / Y**2)
x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)
X, Y = np.meshgrid(x, y)

# FIX: X2 and Y2 were invalid variable names; correct is X**2 and Y**2
Z = np.sin(np.sqrt(X**2 + Y**2))

ax.plot_surface(X, Y, Z)
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_title("Surface plot: sin(sqrt(X^2 + Y^2))")
plt.show()


# ==========================
# Q2. 3D scatter using Tips
# ==========================
print("\n==============================")
print("Q2. 3D scatter using Tips data")
print("==============================\n")

tips = load_dataset_safe("tips")

fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")

ax.scatter(tips["total_bill"], tips["tip"], tips["size"])
# Labels + title (clear chapter-style)
ax.set_xlabel("total_bill")
ax.set_ylabel("tip")
ax.set_zlabel("size")
ax.set_title("3D Scatter: total_bill vs tip vs size (Tips)")
plt.show()

mean_tip = tips["tip"].mean()
mean_total_bill = tips["total_bill"].mean()
corr_tb_tip = tips["total_bill"].corr(tips["tip"])

print("Computed:")
print(f"- mean(tip)        = {mean_tip:.4f}")
print(f"- mean(total_bill) = {mean_total_bill:.4f}")
print(f"- corr(total_bill, tip) = {corr_tb_tip:.4f}\n")

print("Interpretation (2–3 lines):")
print("- The points generally rise as total_bill increases, indicating a positive association with tip.")
print("- It looks linear-ish overall, but with noticeable spread (tips vary for similar total bills).")


# ==========================================
# Q3. 3D surface plot + interpretation (rings)
# ==========================================
print("\n==============================================")
print("Q3. 3D surface plot and interpretation (rings)")
print("==============================================\n")

# Build X, Y using np.meshgrid on range [-10, 10] with 200 points each
x = np.linspace(-10, 10, 200)
y = np.linspace(-10, 10, 200)
X, Y = np.meshgrid(x, y)

# The prompt writes: Z = sin(sqrt(X*2 + Y*2)) which would be invalid (sqrt negative for many points).
# To produce the intended "distance to origin" oscillation rings, we use squared distance:
Z = np.sin(np.sqrt(X**2 + Y**2))

fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")
surf = ax.plot_surface(X, Y, Z, cmap="viridis")

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_title("Sin(distance-to-origin) surface with rings")
fig.colorbar(surf, ax=ax, shrink=0.6, pad=0.1)
plt.show()

print("Answers:")
print("- The repeating rings come from Z depending only on radius r = sqrt(X^2 + Y^2); sin(r) oscillates as r grows.")
print("- The surface has many local peaks and valleys because sin(r) has repeated maxima/minima.\n")


# ==========================================
# Q4. Saddle vs global minimum (shape reasoning)
# ==========================================
print("\n============================================")
print("Q4. Saddle point vs global minimum (surfaces)")
print("============================================\n")

x = np.linspace(-5, 5, 200)
y = np.linspace(-5, 5, 200)
X, Y = np.meshgrid(x, y)

# A) Saddle point surface: Z = X^2 - Y^2
Za = X**2 - Y**2
fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")
ax.plot_surface(X, Y, Za, cmap="viridis")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_title("A) Saddle surface: Z = X^2 - Y^2")
plt.show()

# B) Global minimum bowl surface: Z = X^2 + Y^2
Zb = X**2 + Y**2
fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")
ax.plot_surface(X, Y, Zb, cmap="viridis")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_title("B) Bowl surface: Z = X^2 + Y^2")
plt.show()

print("A) Saddle (X^2 - Y^2) (2–4 lines):")
print("- The surface goes up along the X direction and down along the Y direction.")
print("- In optimization, the origin is a saddle point: not a min or max, because moving in different directions")
print("  can either increase or decrease the function value.\n")

print("B) Bowl (X^2 + Y^2) (2–4 lines):")
print("- The surface curves upward in every direction, forming a convex bowl.")
print("- In optimization, the origin is a clear global minimum because Z >= 0 and increases as you move away.\n")


# ======================================
# Q5. Violin plot + Heatmap (Seaborn only)
# ======================================
print("\n==============================================")
print("Q5. Violin plot + Heatmap (distribution + pivot)")
print("==============================================\n")

# Part A: Violin plot (Tips)
plt.figure(figsize=(7, 4))
sns.violinplot(data=tips, x="day", y="total_bill")
plt.title("Violin plot: total_bill by day (Tips)")
plt.xlabel("day")
plt.ylabel("total_bill")
plt.show()

# Quantitative helpers (so answers are justified)
med_by_day = tips.groupby("day", observed=False)["total_bill"].median().sort_values(ascending=False)

iqr_by_day = (
    tips.groupby("day", observed=False)["total_bill"].quantile(0.75) -
    tips.groupby("day", observed=False)["total_bill"].quantile(0.25)
).sort_values(ascending=False)

highest_median_day = med_by_day.index[0]
largest_spread_day = iqr_by_day.index[0]

print("Part A answers (based on plot + confirmed by medians/IQR):")
print(f"- Highest median total_bill day: {highest_median_day}")
print(f"- Largest spread (highest variability) day: {largest_spread_day}")

# Simple bimodality check (heuristic): look for a clearly multi-peaked KDE in each day distribution
# (This is only a hint; final check should be visual.)
bimodal_hint = []
for day, grp in tips.groupby("day", observed=False):
    vals = grp["total_bill"].dropna().values
    if len(vals) < 10:
        continue
    # crude heuristic: compare histogram peaks count
    hist, edges = np.histogram(vals, bins=10)
    peaks = 0
    for i in range(1, len(hist) - 1):
        if hist[i] > hist[i - 1] and hist[i] > hist[i + 1]:
            peaks += 1
    if peaks >= 2:
        bimodal_hint.append(day)

if bimodal_hint:
    print(f"- Possible bimodal-looking day(s) (verify visually): {', '.join(bimodal_hint)}")
else:
    print("- No strong bimodal day detected by heuristic; verify visually from violin thickness.\n")


# Part B: Heatmap (Flights)
flights = load_dataset_safe("flights")

pivot_flights = flights.pivot_table(
    index="month",
    columns="year",
    values="passengers",
    aggfunc="sum",
    observed=False
)

plt.figure(figsize=(10, 6))
sns.heatmap(pivot_flights, annot=True, fmt="d")
plt.title("Heatmap: passengers (sum) by month/year (Flights)")
plt.xlabel("year")
plt.ylabel("month")
plt.show()

year_totals = pivot_flights.sum(axis=0).sort_values(ascending=False)
top_year = int(year_totals.index[0])

month_means = pivot_flights.mean(axis=1).sort_values(ascending=False)
top_months = month_means.head(3).index.tolist()

print("Part B answers:")
print(f"- Strongest overall passenger volume year: {top_year}")
print(f"- Months repeatedly higher across years (top 3 by average): {', '.join(top_months)}")
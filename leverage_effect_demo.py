"""
杠杆效应演示：为什么X离均值远的点对斜率影响更大
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams

# 设置中文字体
rcParams['font.sans-serif'] = ['SimHei']  # 用黑体显示中文
rcParams['axes.unicode_minus'] = False  # 正常显示负号

# 创建图形
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('杠杆效应演示：X位置如何影响斜率估计', fontsize=16, fontweight='bold')

# ==================== 情况A：点集中在均值附近 ====================
print("=" * 60)
print("情况A：点集中在均值附近")
print("=" * 60)

# 原始数据
x_a = np.array([9, 11])
y_a = np.array([9, 11])
slope_a_original = (y_a[1] - y_a[0]) / (x_a[1] - x_a[0])
print(f"原始数据：X = {x_a}, Y = {y_a}")
print(f"原始斜率 = {slope_a_original:.2f}")

# 扰动后的数据（第二个点Y值+2）
y_a_perturbed = y_a.copy()
y_a_perturbed[1] += 2
slope_a_perturbed = (y_a_perturbed[1] - y_a_perturbed[0]) / (x_a[1] - x_a[0])
print(f"\n扰动后（第二个点Y+2）：Y = {y_a_perturbed}")
print(f"新斜率 = {slope_a_perturbed:.2f}")
print(f"斜率变化 = {slope_a_perturbed - slope_a_original:.2f}")
print(f"斜率变化百分比 = {(slope_a_perturbed - slope_a_original) / slope_a_original * 100:.1f}%")

# 绘制情况A - 原始
ax1 = axes[0, 0]
ax1.scatter(x_a, y_a, s=200, c='blue', zorder=3, edgecolors='black', linewidths=2)
x_line = np.linspace(8, 12, 100)
y_line = slope_a_original * (x_line - 10) + 10  # 过均值点的线
ax1.plot(x_line, y_line, 'b-', linewidth=2, label=f'原始回归线 (斜率={slope_a_original:.2f})')
ax1.axvline(x=10, color='gray', linestyle='--', alpha=0.5, label='X均值=10')
ax1.set_xlabel('X', fontsize=12)
ax1.set_ylabel('Y', fontsize=12)
ax1.set_title('情况A：原始数据（点集中）', fontsize=13, fontweight='bold')
ax1.legend()
ax1.grid(True, alpha=0.3)
ax1.set_xlim(7, 13)
ax1.set_ylim(7, 15)

# 绘制情况A - 扰动后
ax2 = axes[0, 1]
ax2.scatter(x_a, y_a, s=200, c='blue', alpha=0.3, zorder=2, edgecolors='gray', linewidths=2, label='原始点')
ax2.scatter(x_a[1], y_a_perturbed[1], s=200, c='red', zorder=3, edgecolors='black', linewidths=2, label='扰动点(Y+2)')
ax2.arrow(x_a[1], y_a[1], 0, 1.8, head_width=0.3, head_length=0.15, fc='red', ec='red', linewidth=2)
y_line_original = slope_a_original * (x_line - 10) + 10
y_line_perturbed = slope_a_perturbed * (x_line - 10) + 10 + (y_a_perturbed[1] - y_a[1]) * (x_a[1] - 10) / (x_a[1] - x_a[0])
# 重新计算扰动后的回归线
intercept_a = y_a_perturbed[0] - slope_a_perturbed * x_a[0]
y_line_perturbed = slope_a_perturbed * x_line + intercept_a
ax2.plot(x_line, y_line_original, 'b--', linewidth=2, alpha=0.5, label=f'原始线 (斜率={slope_a_original:.2f})')
ax2.plot(x_line, y_line_perturbed, 'r-', linewidth=2, label=f'扰动后 (斜率={slope_a_perturbed:.2f})')
ax2.axvline(x=10, color='gray', linestyle='--', alpha=0.5)
ax2.set_xlabel('X', fontsize=12)
ax2.set_ylabel('Y', fontsize=12)
ax2.set_title(f'情况A：扰动后 → 斜率变化 {slope_a_perturbed - slope_a_original:.2f}',
             fontsize=13, fontweight='bold', color='red')
ax2.legend()
ax2.grid(True, alpha=0.3)
ax2.set_xlim(7, 13)
ax2.set_ylim(7, 15)

# ==================== 情况B：点分散开 ====================
print("\n" + "=" * 60)
print("情况B：点分散开")
print("=" * 60)

# 原始数据
x_b = np.array([1, 100])
y_b = np.array([1, 100])
slope_b_original = (y_b[1] - y_b[0]) / (x_b[1] - x_b[0])
print(f"原始数据：X = {x_b}, Y = {y_b}")
print(f"原始斜率 = {slope_b_original:.4f}")

# 扰动后的数据（第二个点Y值+2）
y_b_perturbed = y_b.copy()
y_b_perturbed[1] += 2
slope_b_perturbed = (y_b_perturbed[1] - y_b_perturbed[0]) / (x_b[1] - x_b[0])
print(f"\n扰动后（第二个点Y+2）：Y = {y_b_perturbed}")
print(f"新斜率 = {slope_b_perturbed:.4f}")
print(f"斜率变化 = {slope_b_perturbed - slope_b_original:.4f}")
print(f"斜率变化百分比 = {(slope_b_perturbed - slope_b_original) / slope_b_original * 100:.1f}%")

# 绘制情况B - 原始
ax3 = axes[1, 0]
ax3.scatter(x_b, y_b, s=200, c='blue', zorder=3, edgecolors='black', linewidths=2)
x_line_b = np.linspace(0, 110, 100)
y_line_b = slope_b_original * (x_line_b - 50.5) + 50.5  # 过均值点的线
ax3.plot(x_line_b, y_line_b, 'b-', linewidth=2, label=f'原始回归线 (斜率={slope_b_original:.4f})')
ax3.axvline(x=50.5, color='gray', linestyle='--', alpha=0.5, label='X均值=50.5')
ax3.set_xlabel('X', fontsize=12)
ax3.set_ylabel('Y', fontsize=12)
ax3.set_title('情况B：原始数据（点分散）', fontsize=13, fontweight='bold')
ax3.legend()
ax3.grid(True, alpha=0.3)
ax3.set_xlim(-5, 110)
ax3.set_ylim(-5, 110)

# 绘制情况B - 扰动后
ax4 = axes[1, 1]
ax4.scatter(x_b, y_b, s=200, c='blue', alpha=0.3, zorder=2, edgecolors='gray', linewidths=2, label='原始点')
ax4.scatter(x_b[1], y_b_perturbed[1], s=200, c='red', zorder=3, edgecolors='black', linewidths=2, label='扰动点(Y+2)')
ax4.arrow(x_b[1], y_b[1], 0, 1.5, head_width=3, head_length=0.5, fc='red', ec='red', linewidth=2)
# 重新计算扰动后的回归线
intercept_b = y_b_perturbed[0] - slope_b_perturbed * x_b[0]
y_line_b_original = slope_b_original * x_line_b + (y_b[0] - slope_b_original * x_b[0])
y_line_b_perturbed = slope_b_perturbed * x_line_b + intercept_b
ax4.plot(x_line_b, y_line_b_original, 'b--', linewidth=2, alpha=0.5, label=f'原始线 (斜率={slope_b_original:.4f})')
ax4.plot(x_line_b, y_line_b_perturbed, 'r-', linewidth=2, label=f'扰动后 (斜率={slope_b_perturbed:.4f})')
ax4.axvline(x=50.5, color='gray', linestyle='--', alpha=0.5)
ax4.set_xlabel('X', fontsize=12)
ax4.set_ylabel('Y', fontsize=12)
ax4.set_title(f'情况B：扰动后 → 斜率变化 {slope_b_perturbed - slope_b_original:.4f}',
             fontsize=13, fontweight='bold', color='green')
ax4.legend()
ax4.grid(True, alpha=0.3)
ax4.set_xlim(-5, 110)
ax4.set_ylim(-5, 110)

plt.tight_layout()
plt.savefig('leverage_effect_comparison.png', dpi=300, bbox_inches='tight')
print("\n" + "=" * 60)
print("图片已保存为 leverage_effect_comparison.png")
print("=" * 60)

# ==================== 对比总结 ====================
print("\n" + "=" * 60)
print("对比总结")
print("=" * 60)
print(f"同样的Y值扰动（+2）：")
print(f"  情况A（点集中）：斜率变化 = {slope_a_perturbed - slope_a_original:.2f}")
print(f"  情况B（点分散）：斜率变化 = {slope_b_perturbed - slope_b_original:.4f}")
print(f"\n情况A的斜率变化是情况B的 {(slope_a_perturbed - slope_a_original) / (slope_b_perturbed - slope_b_original):.1f} 倍！")
print("\n结论：X离均值越远，对斜率的'撬动能力'越弱（杠杆臂长，更稳定）")
print("     X离均值越近，对斜率的'撬动能力'越强（杠杆臂短，容易转动）")
print("=" * 60)

plt.show()

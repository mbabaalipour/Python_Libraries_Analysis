import matplotlib.pyplot as plt
import numpy as np

# ========== Data ==========
np.random.seed(576)
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
sales = np.random.randint(0, 50, 12)
cost = np.random.uniform(0, 50, 12)
profit = sales - cost

# ========== 1. Sales Trend ==========
plt.figure(figsize=(10, 5))
plt.plot(months, sales, marker='o', color='blue', linewidth=2, label='Sales')
plt.title("Sales Trend Per Month", fontweight='bold', fontsize=14)
plt.xlabel("Months", fontsize=10, fontweight='bold')
plt.ylabel("Sales", fontsize=10, fontweight='bold')
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig('sales_trend.png')
plt.show()

# ========== 2. Monthly Profit ==========
colors = ['green' if p > 0 else 'red' for p in profit]

plt.figure(figsize=(10, 5))
plt.bar(months, profit, color=colors, label='Profit')
plt.axhline(y=0, color='black', linewidth=1)
plt.title("Profit Per Month", fontweight='bold', fontsize=14)
plt.xlabel("Months", fontsize=10, fontweight='bold')
plt.ylabel("Profit", fontsize=10, fontweight='bold')
plt.legend()
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('profit_per_month.png')
plt.show()

# ========== 3. Scattering Profit vs Cost ==========
plt.figure(figsize=(8, 6))
plt.scatter(profit, cost, color='purple', alpha=0.7, s=80)
plt.title("Cost vs Profit Scatter Plot", fontweight='bold', fontsize=14)
plt.xlabel("Profit", fontsize=10, fontweight='bold')
plt.ylabel("Cost", fontsize=10, fontweight='bold')
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('cost_profit_scatter.png')
plt.show()
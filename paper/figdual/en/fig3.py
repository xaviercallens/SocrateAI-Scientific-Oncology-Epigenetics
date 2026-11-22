import numpy as np, matplotlib.pyplot as plt

def rate(age, r=1.0, g=0.088, rho=1.0, lag=5):
    t = np.maximum(age - lag, 0)       # 5 years between malignant cell and death
    return r * rho * (np.exp(g * t) - 1) / g

age = np.linspace(0, 80, 200)
base = rate(age)
plt.figure(figsize=(8, 3.2))
plt.plot(age, base, "k", label="base setting")
plt.plot(age, rate(age, r=2.0), "k--", label="initiation doubled")
plt.plot(age, rate(age, g=0.110), "k:", label="growth a quarter faster")
plt.xlabel("age (years)"); plt.ylabel("rate (arbitrary unit)"); plt.legend()
plt.tight_layout(); plt.savefig("fig3.pdf")
print("rate at 70 multiplied by:", round(float(rate(70, g=0.110) / rate(70)), 1))

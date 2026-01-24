import numpy as np 
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import math

h = 0.1
dt = 0.001

t = float(input("Time at which you want the solution: "))

r = dt/(h**2) # The first taylor coefficient

# Setting up the grid
x = np.arange(0, 1+h, h)
N = len(x)

# Initial conditions
U = np.zeros(len(x))
mid = N//2

for i in range (0, mid+1):
    U[i] = i*h

for i in range (mid+1, N):
    U[i] = 1 - i*h


n_steps = int(t/dt)
U_new = U.copy()

U_history = [U.copy()]

for _ in range(n_steps):
    for i in range (1, N-1):
        U_new[i] = U[i] + r*(U[i+1]- 2*U[i] + U[i-1])
    
    # Boundary conditions
    U_new[0] = U_new[1]
    U_new[-1] = U_new[-2]

    U[:] = U_new[:]
    
    U_history.append(U.copy())

# --- Plotting Module (All Plots Overlay) ---

plt.figure(figsize=(10, 6))


colors = cm.jet(np.linspace(0, 1, len(U_history)))


for i, snapshot in enumerate(U_history):
    # Optional: If n_steps is huge (>1000), plotting every line will be slow.
    # You can uncomment the next line to skip frames (e.g., plot every 5th step):
    # if i % 5 != 0: continue
    
    plt.plot(x, snapshot, color=colors[i], linewidth=1, alpha=0.6)

# Add a colorbar to show what the colors mean
sm = plt.cm.ScalarMappable(cmap=cm.jet, norm=plt.Normalize(vmin=0, vmax=t))
plt.colorbar(sm, label='Time (t)',ax=plt.gca())

plt.xlabel('Position (x)')
plt.ylabel('Temperature (U)')
plt.title(f'Time Evolution of Temperature (0 to {t}s)')
plt.grid(True)

filename = "heat_equation_plot_Neumann.png"
plt.savefig(filename, dpi=300, bbox_inches='tight')
print(f"Plot saved successfully as '{filename}'")

plt.show()
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import numpy as np

from skimage import util
from skimage.util import random_noise
from skimage import data

img = mpimg.imread("/Users/ankit/Development/mmip/2D Heat Equation/573447395_17941102806086282_1417715694672550237_n.jpg")
img = np.mean(img,axis = 2)

ref = np.clip(np.rint(img), 0, 255).astype(np.uint8) # converting to float

noisy = random_noise(ref,mode = 'gaussian',var = 0.09) # grayscale

M,N = noisy.shape

U = noisy.copy() # initialising the entire image since we dont need  0 at the boundary
U_old = U.copy()
t = 1
dt = 0.1

nitr = int(t/dt)# no. of iterations
r = dt

def neumann_bc(U):
    U[0,  :] = U[1,  :]
    U[-1, :] = U[-2, :]
    U[:,  0] = U[:,  1]
    U[:, -1] = U[:, -2]
    return U

for n in range (nitr): # evolving to t
    neumann_bc(U_old)
    U = U_old.copy() # safety to not carry over unintended values
    for i in range(1,M-1):
        for j in range(1,N-1):
            U[i,j] = U_old[i,j] + r*(U_old[i+1,j] + U_old[i-1,j] + U_old[i,j+1] + U_old[i,j-1]- 4*U_old[i,j]) 
    neumann_bc(U)
    U_old = U.copy()
    fig, axes = plt.subplots(1, 3,  figsize=(15, 5))


    axes[0].imshow(img, cmap="gray")
    axes[0].set_title("Original Image")
    axes[0].axis("off")


    axes[1].imshow(noisy, cmap="gray")
    axes[1].set_title(f"Noisy Image")
    axes[1].axis("off")

    axes[2].imshow(U_old, cmap="gray") #evolving/denoised result
    axes[2].set_title(f"Denoised (t={(n+1)*dt:.2f})")
    axes[2].axis("off")


    filename = "2d_dirichlett_denoise.png"
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    print(f"Plot saved successfully as '{filename}'")

    plt.show()
    
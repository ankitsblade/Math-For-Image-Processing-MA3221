# MMIP - Mathematical Methods in Image Processing

A Python implementation of numerical methods for solving the heat equation in 1D and 2D, with applications to image denoising.

## Overview

This project implements finite difference methods to solve the heat equation with different boundary conditions:
- **1D Heat Equation**: Solutions with Dirichlet and Neumann boundary conditions
- **2D Heat Equation**: Image denoising using the heat equation as a diffusion filter

The heat equation is a fundamental partial differential equation (PDE) that models the distribution of heat (or temperature variation) over time. In image processing, it can be used as a smoothing filter to reduce noise while preserving important features.

## Features

- ✨ 1D heat equation solver with Dirichlet boundary conditions
- ✨ 1D heat equation solver with Neumann boundary conditions
- ✨ 2D heat equation solver for image denoising (Dirichlet)
- ✨ 2D heat equation solver for image denoising (Neumann)
- 📊 Visualization of solutions using matplotlib
- 🔬 Interactive Jupyter notebooks for exploration

## Installation

This project requires Python 3.14 or higher.

### Clone the repository

```bash
git clone <repository-url>
cd mmip
```

### Install dependencies

```bash
pip install -e .
```

Or install dependencies manually:

```bash
pip install numpy scikit-image scikit-learn seaborn matplotlib ipykernel
```

## Usage

### 1D Heat Equation

#### Dirichlet Boundary Conditions

```bash
cd "1D Heat Equation"
python dirchlett.py
```

When prompted, enter the time at which you want to see the solution.

#### Neumann Boundary Conditions

```bash
cd "1D Heat Equation"
python Neumann.py
```

### 2D Heat Equation (Image Denoising)

#### Dirichlet Boundary Conditions

```bash
cd "2D Heat Equation"
python d.py
```

#### Neumann Boundary Conditions

```bash
cd "2D Heat Equation"
python neumann2.py
```

The 2D scripts will:
1. Load an image
2. Add Gaussian noise to the image
3. Apply heat equation diffusion to denoise the image
4. Display the original, noisy, and denoised images

### Jupyter Notebooks

Interactive notebooks are available for experimentation:

```bash
jupyter notebook test.ipynb
```

Or for 2D examples:

```bash
cd "2D Heat Equation"
jupyter notebook test2.ipynb
```

## Mathematical Background

### The Heat Equation

The 1D heat equation is given by:

$$\frac{\partial u}{\partial t} = \alpha \frac{\partial^2 u}{\partial x^2}$$

The 2D heat equation is:

$$\frac{\partial u}{\partial t} = \alpha \left(\frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2}\right)$$

### Numerical Method

This implementation uses the **Explicit Finite Difference Method** (Forward Euler in time, centered differences in space):

$$u_i^{n+1} = u_i^n + r(u_{i+1}^n - 2u_i^n + u_{i-1}^n)$$

where $r = \frac{\Delta t}{h^2}$ is the mesh ratio parameter.

### Boundary Conditions

- **Dirichlet**: Fixed values at boundaries ($u(0,t) = 0$, $u(L,t) = 0$)
- **Neumann**: Fixed derivatives at boundaries ($\frac{\partial u}{\partial x}|_{boundary} = 0$)

## Project Structure

```
mmip/
├── README.md
├── pyproject.toml
├── test.ipynb
├── 1D Heat Equation/
│   ├── dirchlett.py      # 1D solver with Dirichlet BC
│   └── Neumann.py         # 1D solver with Neumann BC
└── 2D Heat Equation/
    ├── d.py               # 2D image denoising with Dirichlet BC
    ├── neumann2.py        # 2D image denoising with Neumann BC
    └── test2.ipynb        # Interactive 2D examples
```

## Dependencies

- `numpy` - Numerical computations
- `matplotlib` - Plotting and visualization
- `scikit-image` - Image processing utilities
- `scikit-learn` - Machine learning utilities
- `seaborn` - Statistical visualization
- `ipykernel` - Jupyter notebook support

## Applications

- **Image Denoising**: Remove Gaussian noise from images while preserving edges
- **Image Smoothing**: Blur images in a controlled manner
- **Understanding PDEs**: Educational tool for learning numerical methods
- **Feature Detection**: Preprocessing step for computer vision tasks

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

## License

[Add your license here]

## References

- Perona, P., & Malik, J. (1990). Scale-space and edge detection using anisotropic diffusion.
- Weickert, J. (1998). Anisotropic diffusion in image processing.

## Contact

[Add your contact information here]

# Galaxy Rotation Curve Analysis Using the SPARC Database
## Overview
This is an ongoing, self-driven astrophysics project analyzing galactic mass distributions using the SPARC (Spitzer Photometry & Accurate Rotation Curves) database (Lelli, McGaugh & Schombert 2016). By decomposing observed HI/Hα rotation curves into their baryonic components (gas, stellar disk, and bulge) derived from 3.6 μm Spitzer photometry, this project models various dark matter halo profiles across late-type galaxies.
## Physics and Methodology
For each galaxy, the total baryonic circular velocity V<sub>bar</sub> is computed from the SPARC mass model columns assuming stellar mass-to-light ratios Y<sub>disk</sub> = 0.5 and Y<sub>bul</sub> = 0.7:
<div align="center">
V²<sub>bar</sub> = |V<sub>gas</sub>|V<sub>gas</sub> + Y<sub>disk</sub>V²<sub>disk</sub> + Y<sub>bul</sub>V²<sub>bul</sub>
</div>
<br>
The remaining velocity discrepancy is modeled by fitting theoretical dark matter halo density profiles (e.g., NFW, Burkert, or Pseudo-Isothermal) such that:
<div align="center">
V²<sub>obs</sub> = |V<sub>bar</sub>|V<sub>bar</sub> + V²<sub>DM</sub>
</div>
<br>

## Project Roadmap and Progress

- [x] Set-up data-loading scripts to parse and clean the dataset
- [x] Plot raw observed rotation curves (V<sub>obs</sub> vs. radius R)
- [x] Implement baryonic velocity model (gas + disk + bulge)
- [x] Fit NFW dark matter halo model using differential evolution followed by nonlinear least squares
- [x] Calculate reduced χ² and 2σ inlier fraction for all galaxies
- [ ] Fit cored dark matter halo profiles (Burkert / Pseudo-Isothermal) for comparison

## Tools and Libraries

- Language: Python 3
- Scientific Computing: numpy, scipy, pandas
- Visualization: matplotlib

## How to Run

1. Clone the repository:

<code>git clone https://github.com/dishisaxena9/galaxy-rotation-curves.git
cd galaxy-rotation-curves</code>

2. Install dependencies:

<code>pip install -r requirements.txt</code>

3. Run the exploratory notebooks in notebooks/

<code>cd notebooks/
python -m notebook</code>

**NOTE:** To view large notebooks without cloning, copy and paste the file URL into https://nbviewer.org

## Data Attribution

This project uses publicly available data from the SPARC Database introduced by:

- Lelli, F., McGaugh, S. S., & Schombert, J. M. (2016). *SPARC: Mass Models for 175 Disk Galaxies with Spitzer Photometry and Accurate Rotation Curves*. https://doi.org/10.48550/arXiv.1606.09251

## Other References

- Rubin, V. C., Thonnard, N., & Ford, W. K. J. (1978). *Extended rotation curves of high-luminosity spiral galaxies. IV - systematic dynamical properties, SA through SC*. https://doi.org/10.1086/182804

- Freese, K., Fields, B., & Graff, D., (1999). *Limits on Stellar Objects as the Dark Matter of Our Halo: Nonbaryonic Dark Matter Seems to be Required*. https://doi.org/10.48550/arXiv.astro-ph/9904401

- Navarro, J. F., Frenk, C. S., & White, S. D. M. (1997). *A Universal Density Profile from Hierarchical Clustering*. https://doi.org/10.48550/arXiv.astro-ph/9611107

- Li, P., Lelli, F., McGaugh, S., & Schombert, J. (2020) *A comprehensive catalog of dark matter halo models for SPARC galaxies* https://doi.org/10.48550/arXiv.2001.10538

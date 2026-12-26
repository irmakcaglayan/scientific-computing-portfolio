import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from analysis import invariant_mass

# Particle Data Group (2026) masses in GeV
PDG = {"J/ψ": 3.0969, "Υ(1S)": 9.4604, "Z": 91.1879}
# Search window and bin width in GeV for each particle
WINDOWS = {"J/ψ": (2.9, 3.3, 0.02), "Υ(1S)": (9.0, 9.8, 0.05), "Z": (80, 100, 1.0)}

events = pd.read_csv("MuRun2010B.csv")
events.columns = events.columns.str.strip()
columns = ["E1", "px1", "py1", "pz1", "E2", "px2", "py2", "pz2"]
mass = invariant_mass(*[events[c] for c in columns])

# Neutral particles decay into muons with opposite charges
opposite = events["Q1"] != events["Q2"]
print(f"Events: {len(events)}, opposite charge: {opposite.sum()}, same charge: {(~opposite).sum()}")

for name, (low, high, width) in WINDOWS.items():
    counts, edges = np.histogram(mass[opposite], bins=round((high - low) / width), range=(low, high))
    i = counts.argmax()
    print(f"{name}: highest bin {edges[i]:.2f}-{edges[i + 1]:.2f} GeV, PDG mass {PDG[name]:.4f} GeV")

bins = np.geomspace(2, 110, 300)
fig, ax = plt.subplots(figsize=(10, 6))
ax.hist(mass[opposite], bins=bins, histtype="step", linewidth=1.6, color="#257de0", label="Opposite charge (signal + background)")
ax.hist(mass[~opposite], bins=bins, histtype="step", linewidth=1.2, color="#f47230", label="Same charge (background check)")
for name, value in PDG.items():
    ax.axvline(value, color="gray", linestyle=":", linewidth=1)
    ax.text(value * 1.03, 4000, name, fontsize=12)

ax.set(xscale="log", yscale="log", ylim=(0.8, 7000), xlim=(2, 110))
ax.set_xticks([2, 3, 5, 10, 20, 50, 100], ["2", "3", "5", "10", "20", "50", "100"])
ax.set_xlabel("Dimuon invariant mass [GeV]")
ax.set_ylabel("Events per bin")
ax.set_title("CMS dimuon spectrum, 100,000 events from 2010 open data")
ax.legend(frameon=False, loc="lower left")
fig.savefig("results/mass_spectrum.png", dpi=150, bbox_inches="tight")
print("Saved results/mass_spectrum.png")

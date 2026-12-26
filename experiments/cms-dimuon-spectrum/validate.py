import numpy as np
import pandas as pd

from analysis import invariant_mass

events = pd.read_csv("MuRun2010B.csv")
events.columns = events.columns.str.strip()

columns = ["E1", "px1", "py1", "pz1", "E2", "px2", "py2", "pz2"]
mass = invariant_mass(*[events[c] for c in columns])

# Compare our result with the CERN reference values
diff = np.abs(mass - events["M"])
print(f"Events: {len(events)}")
print(f"Mean absolute error: {diff.mean():.6f} GeV")
print(f"Median absolute error: {diff.median():.6f} GeV")
print(f"Max absolute error: {diff.max():.4f} GeV")
print(f"Events with error > 0.01 GeV: {(diff > 0.01).sum()}")

# Look at the worst event
worst = diff.idxmax()
print(events.loc[worst, ["E1", "E2", "M"]])

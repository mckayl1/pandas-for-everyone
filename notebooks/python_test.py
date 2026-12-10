# %% [markdown]
# # Setup test
# Run each cell with Shift+Enter. Every cell should run without errors.
# If a "Run Cell" link shows above each `# %%` line, VS Code sees the cells.

# %% 1. Python and package versions
import sys

import matplotlib
import numpy as np
import pandas as pd
import seaborn as sns

print("Python    :", sys.version.split()[0])
print("pandas    :", pd.__version__)
print("numpy     :", np.__version__)
print("seaborn   :", sns.__version__)
print("matplotlib:", matplotlib.__version__)

# %% 2. Variables persist between cells
x = 42
print("x is set to", x)

# %% 3. This cell uses x from the cell above
# If you see 84, cells are sharing one session.
print(x * 2)

# %% 4. Build a small DataFrame
df = pd.DataFrame(
    {
        "name": ["a", "b", "c", "d"],
        "value": [10, 20, 15, 30],
        "group": ["x", "x", "y", "y"],
    }
)
df  # the last expression in a cell is displayed in the Interactive Window

# %% 5. Groupby / aggregation
df.groupby("group")["value"].agg(["mean", "sum"])

# %% 6. Plot (should appear inline in the Interactive Window)
sns.barplot(data=df, x="name", y="value", hue="group")

# %% 7. Load a book dataset (optional)
# Run this from the project root, or adjust the path.
from pathlib import Path

candidates = [Path("data/gapminder.tsv"), Path("../data/gapminder.tsv")]
path = next((p for p in candidates if p.exists()), None)

if path is None:
    print("gapminder.tsv not found. Check your working directory:", Path.cwd())
else:
    gapminder = pd.read_csv(path, sep="\t")
    print("Loaded", path, "with shape", gapminder.shape)
    display(gapminder.head())

# %% 8. Optional packages the book uses
for pkg in ["openpyxl", "statsmodels", "sklearn", "pyarrow", "numba"]:
    try:
        __import__(pkg)
        print(f"OK       {pkg}")
    except ImportError:
        print(f"MISSING  {pkg}  ->  uv pip install {pkg}")

# %%
print("All done!")
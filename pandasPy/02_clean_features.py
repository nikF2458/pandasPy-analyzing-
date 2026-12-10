
# %% [markdown]
# # Lesson 2: Cleaning & Feature Engineering
# Turn mixed text columns into real numbers and create derived metrics.

# %%

import pandas as pd

ls = pd .read_csv ('Assetto_Corsa_Cars.csv')

# %% [markdown]

# Raw values before cleaning:

# %%

ls [['Car', 'Displacement', 'Transmission', 'Engine', 'Power (hp in game)']] .head (10)

# %% [markdown]

# Parse Displacement (cm³ and L) into numeric cc:

# %%

cc_vals = []
for val in ls ['Displacement']:
    if pd .isna (val):
        cc_vals .append (None)
        continue
    s = str (val) .strip () .lower ()
    if 'cm' in s:
        cc_vals .append (float (s .replace ('cm³', '') .replace (',', '') .strip ()))
    elif 'l' in s:
        cc_vals .append (1000 * float (s .replace ('l', '') .replace (',', '.') .strip ()))
    else:
        cc_vals .append (None)

ls ['Displacement_cc'] = pd .to_numeric (cc_vals)

# %% [markdown]

# Extract gear count and cylinder count with regex + astype:

# %%

ls ['Gears'] = ls ['Transmission'] .str .extract (r'(\d+)') .astype (float)
ls ['Cylinders'] = ls ['Engine'] .str .extract (r'(\d+)') .astype (float)

# %% [markdown]

# Create a new feature column (HP per liter):

# %%

ls ['HP_Per_Liter'] = ls ['Power (hp in game)'] / ls ['Displacement_cc'] * 1000

# %% [markdown]

# Preview cleaned and engineered columns:

# %%

ls [['Car', 'Displacement_cc', 'Cylinders', 'Gears', 'HP_Per_Liter']] .head (10)



# %% [markdown]
# # Lesson 5: Missing Values & String Methods
# Audit nulls, fill or drop missing entries, and clean/search text columns with .str.

# %%

import pandas as pd

ls = pd .read_csv ('Assetto_Corsa_Cars.csv')

# %% [markdown]

# Count missing (NaN) values per column:

# %%

ls .isna () .sum ()

# %% [markdown]

# Inspect rows where Layout or Transmission is missing:

# %%

ls [ls ['Layout'] .isna () | ls ['Transmission'] .isna ()] [['Car', 'Layout', 'Transmission', 'Engine']] .head (10)

# %% [markdown]

# Fill missing string values with a placeholder (.fillna):

# %%

ls ['Layout_clean'] = ls ['Layout'] .fillna ('Unknown')
ls ['Layout_clean'] .value_counts ()

# %% [markdown]

# Normalize whitespace and case on text columns (.str.strip / .str.lower):

# %%

ls ['Car_clean'] = ls ['Car'] .str .strip ()
ls ['Aspiration_lower'] = ls ['Aspiration'] .str .strip () .str .lower ()
ls [['Car', 'Car_clean', 'Aspiration', 'Aspiration_lower']] .head (8)

# %% [markdown]

# Search text with .str.contains() (case-insensitive, na=False avoids NaN errors):

# %%

supra_rows = ls [ls ['Car'] .str .contains ('supra', case = False, na = False)]
supra_rows [['Car', 'Engine', 'Power (hp in game)']]

# %% [markdown]

# Drop rows missing core numeric specs (.dropna(subset=...)):

# %%

complete_specs = ls .dropna (subset = ['Weight (kg in game)', 'Power (hp in game)'])
ls .shape, complete_specs .shape


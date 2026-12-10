
# %% [markdown]
# # Lesson 3: Filtering & Sorting
# Slice subsets of cars with boolean conditions and rank them with sort_values.

# %%

import pandas as pd

ls = pd .read_csv ('Assetto_Corsa_Cars.csv')

# Parse Displacement into cc and create HP_Per_Liter so this file runs standalone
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
ls ['HP_Per_Liter'] = ls ['Power (hp in game)'] / ls ['Displacement_cc'] * 1000

# %% [markdown]

# Single condition: FR (front-engine, rear-wheel drive) cars:

# %%

fr_cars = ls [ls ['Layout'] == 'FR']
fr_cars [['Car', 'Layout', 'Power (hp in game)']] .head (5)

# %% [markdown]

# Multiple conditions (& for AND, | for OR): lightweight & high power:

# %%

light_punchy = ls [(ls ['Weight (kg in game)'] < 1100) & (ls ['Power (hp in game)'] >= 250)]
light_punchy [['Car', 'Weight (kg in game)', 'Power (hp in game)', 'Hp per ton']] .head (5)

# %% [markdown]

# Filter by a list of allowed values with .isin():

# %%

layouts = ls [ls ['Layout'] .isin (['FR', 'MR', 'RR'])]
layouts [['Car', 'Layout']] .head (5)

# %% [markdown]

# Sort descending by Hp per ton (top 5):

# %%

ls .sort_values ('Hp per ton', ascending = False) [['Car', 'Hp per ton', 'Power (hp in game)']] .head (5)

# %% [markdown]

# Sort by multiple columns: Layout ascending, then HP_Per_Liter descending:

# %%

ls .sort_values (['Layout', 'HP_Per_Liter'], ascending = [True, False]) [['Car', 'Layout', 'HP_Per_Liter']] .head (8)


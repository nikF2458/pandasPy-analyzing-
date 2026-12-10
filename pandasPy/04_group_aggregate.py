
# %% [markdown]
# # Lesson 4: Grouping & Aggregation
# Split rows into groups by category and compute summary metrics per group.

# %%

import pandas as pd

ls = pd .read_csv ('Assetto_Corsa_Cars.csv')

ls ['Cylinders'] = ls ['Engine'] .str .extract (r'(\d+)') .astype (float)

# %% [markdown]

# Value counts for categorical columns (Layout & Aspiration):

# %%

ls ['Layout'] .value_counts (dropna = False)
ls ['Aspiration'] .value_counts (dropna = False)

# %% [markdown]

# Mean power and weight grouped by Layout:

# %%

ls .groupby ('Layout', dropna = False) [['Power (hp in game)', 'Weight (kg in game)']] .mean ()

# %% [markdown]

# Multiple aggregations at once with .agg():

# %%

ls .groupby ('Layout', dropna = False) .agg (
    count = ('Car', 'count'),
    avg_hp = ('Power (hp in game)', 'mean'),
    max_hp = ('Power (hp in game)', 'max'),
    avg_hp_per_ton = ('Hp per ton', 'mean')
)

# %% [markdown]

# Group by multiple columns (Layout + Aspiration):

# %%

ls .groupby (['Layout', 'Aspiration'], dropna = False) [['Power (hp in game)', 'Hp per ton']] .mean () .round (1)

# %% [markdown]

# Group by extracted cylinder count and reset_index() for clean columns:

# %%

cyl_stats = (
    ls .groupby ('Cylinders', dropna = False) ['Power (hp in game)']
    .agg (['count', 'mean', 'min', 'max'])
    .reset_index ()
)
cyl_stats


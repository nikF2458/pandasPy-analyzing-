
# %% [markdown]
# # Lesson 7: Indexing, Selecting & Reshaping
# Use .loc[], .iloc[], and .query() for precision slicing, then reshape with pivot_table(), crosstab(), and melt().

# %%

import pandas as pd

ls = pd .read_csv ('Assetto_Corsa_Cars.csv')

# %% [markdown]

# Position-based slicing with .iloc[rows, cols]:

# %%

ls .iloc [0:5, 0:4]

# %% [markdown]

# Label/condition slicing with .loc[rows, cols]:

# %%

ls .loc [ls ['Layout'] == 'MR', ['Car', 'Layout', 'Power (hp in game)', 'Weight (kg in game)']] .head (8)

# %% [markdown]

# Readable condition filtering with .query() (backticks for column names with spaces):

# %%

ls .query ("`Power (hp in game)` > 600 and `Weight (kg in game)` < 1300") [['Car', 'Power (hp in game)', 'Weight (kg in game)']] .head (8)

# %% [markdown]

# Pivot table: average power by Layout (rows) and Aspiration (columns):

# %%

piv = ls .pivot_table (
    values = 'Power (hp in game)',
    index = 'Layout',
    columns = 'Aspiration',
    aggfunc = 'mean'
) .round (1)
piv

# %% [markdown]

# Frequency cross-tabulation with pd.crosstab():

# %%

pd .crosstab (ls ['Layout'], ls ['Aspiration'], margins = True)

# %% [markdown]

# Reshape wide columns back to long format with .melt():

# %%

melted = ls [['Car', 'Weight (kg in game)', 'Power (hp in game)', 'Hp per ton']] .head (4) .melt (
    id_vars = 'Car',
    value_vars = ['Weight (kg in game)', 'Power (hp in game)', 'Hp per ton'],
    var_name = 'Metric',
    value_name = 'Value'
)
melted


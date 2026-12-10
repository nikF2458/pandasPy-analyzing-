
# %% [markdown]
# # Lesson 1: Inspecting Data
# Quick look at columns, types, and summary stats.

# %%

import pandas as pd

ls = pd .read_csv ('Assetto_Corsa_Cars.csv')

# %% [markdown]

# Table dimensions (rows, columns):

# %%

ls .shape

# %% [markdown]

# Column names:

# %%

ls .columns

# %% [markdown]

# Data types per column:

# %%

ls .dtypes

# %% [markdown]

# First 3 rows:

# %%

ls .head (3)

# %% [markdown]

# Last 3 rows:

# %%

ls .tail (3)

# %% [markdown]

# Non-null counts, dtypes, and memory usage:

# %%

ls .info ()

# %% [markdown]

# Summary statistics for numeric columns:

# %%

ls .describe ()


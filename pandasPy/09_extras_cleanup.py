
# %% [markdown]
# # Lesson 9: Extra Methods, Cleanup & Display Options
# Cover remaining handy functions: sampling, top/bottom N, duplicates, renaming/dropping, .apply(), .join(), and display options.

# %%

import pandas as pd

pd .set_option ('display.max_columns', None)
pd .set_option ('display.max_columns', 8)
pd .set_option ('display.width', 120)
pd .set_option ('display.colheader_justify', 'center')

ls = pd .read_csv ('Assetto_Corsa_Cars.csv')

# %% [markdown]

# Random row sample (.sample) and fast top/bottom N (.nlargest / .nsmallest):

# %%

ls .sample (5, random_state = 42) [['Car', 'Layout', 'Power (hp in game)']]
ls .nlargest (5, 'Power (hp in game)') [['Car', 'Power (hp in game)', 'Weight (kg in game)']]
ls .nsmallest (5, 'Weight (kg in game)') [['Car', 'Weight (kg in game)', 'Power (hp in game)']]

# %% [markdown]

# Check and drop duplicate rows (.duplicated / .drop_duplicates):

# %%

ls .duplicated () .sum ()
deduped = ls .drop_duplicates (subset = ['Car'], keep = 'first')
ls .shape, deduped .shape

# %% [markdown]

# Rename columns (.rename) and drop unwanted columns (.drop):

# %%

renamed = ls .rename (columns = {
    'Power (hp in game)': 'HP',
    'Weight (kg in game)': 'Weight_kg',
    'Hp per ton': 'HP_per_ton'
})
trimmed = renamed .drop (columns = ['Differential'])
trimmed [['Car', 'HP', 'Weight_kg', 'HP_per_ton']] .head (5)

# %% [markdown]

# Row/column custom function with .apply() (axis=0 down columns, axis=1 across rows):

# %%

def power_tag (row):
    hp = row ['Power (hp in game)']
    if pd .isna (hp):
        return 'Missing'
    return '500+ HP' if hp >= 500 else 'Under 500 HP'

ls ['Power_Tag'] = ls .apply (power_tag, axis = 1)
ls [['Car', 'Power (hp in game)', 'Power_Tag']] .head (8)

# %% [markdown]

# Join by index with .join() (useful when indexing on a key):

# %%

by_car = ls .set_index ('Car')
extra_info = pd .DataFrame ({
    'Track_Ready': [True, False]
}, index = ['Abarth 500 Assetto Corse', 'Abarth 595 SS'])

by_car .join (extra_info) [['Layout', 'Power (hp in game)', 'Track_Ready']] .head (6)

# %% [markdown]

# Quick note on other I/O & date helpers (pd.to_datetime, read_json, read_excel, read_sql):

# %%

sample_dates = pd .to_datetime (['2014-05-08', '2016-12-20', '2018-02-14'])
sample_dates


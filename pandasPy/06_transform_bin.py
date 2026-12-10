
# %% [markdown]
# # Lesson 6: Transforming & Binning
# Create new columns with .assign() and .map(), group numbers into tiers with .cut() / .qcut(), and encode categories.

# %%

import pandas as pd

ls = pd .read_csv ('Assetto_Corsa_Cars.csv')

# %% [markdown]

# Bin continuous power and power-to-weight into labeled buckets (.cut and .qcut):

# %%

ls ['Power_Tier'] = pd .cut (
    ls ['Power (hp in game)'],
    bins = [0, 250, 500, 800, 2000],
    labels = ['Street', 'Sport', 'Super', 'Hyper']
)

ls ['Hp_Ton_Quartile'] = pd .qcut (
    ls ['Hp per ton'],
    q = 4,
    labels = ['Q1_Low', 'Q2_Mid', 'Q3_High', 'Q4_Top'],
    duplicates = 'drop'
)

ls [['Car', 'Power (hp in game)', 'Power_Tier', 'Hp per ton', 'Hp_Ton_Quartile']] .head (10)

# %% [markdown]

# Map short layout codes to readable labels with .map():

# %%

layout_names = {
    'FF': 'Front Engine / Front Wheel',
    'FR': 'Front Engine / Rear Wheel',
    'MR': 'Mid Engine / Rear Wheel',
    'RR': 'Rear Engine / Rear Wheel',
    'F4': 'Front Engine / AWD'
}

ls ['Layout_Desc'] = ls ['Layout'] .map (layout_names) .fillna ('Other / Unknown')
ls [['Car', 'Layout', 'Layout_Desc']] .head (10)

# %% [markdown]

# Add multiple derived columns cleanly in one chain with .assign():

# %%

ls_plus = ls .assign (
    Power_to_Weight_100 = (ls ['Power (hp in game)'] / ls ['Weight (kg in game)']) * 100,
    Is_High_Hp = ls ['Power (hp in game)'] >= 500
)

ls_plus [['Car', 'Power_to_Weight_100', 'Is_High_Hp']] .head (8)

# %% [markdown]

# Turn a categorical column into indicator columns with pd.get_dummies():

# %%

aspiration_dummies = pd .get_dummies (ls ['Aspiration'], prefix = 'Asp', dtype = int)
pd .concat ([ls [['Car', 'Aspiration']] .head (6), aspiration_dummies .head (6)], axis = 1)


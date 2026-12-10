
# %% [markdown]
# # Lesson 8: Combining & Exporting
# Stack tables with pd.concat(), join extra metadata with pd.merge(), and export results to CSV or JSON.

# %%

import pandas as pd

ls = pd .read_csv ('Assetto_Corsa_Cars.csv')

# %% [markdown]

# Combine two filtered slices vertically with pd.concat():

# %%

top_hp = ls .sort_values ('Power (hp in game)', ascending = False) .head (3)
lightest = ls .sort_values ('Weight (kg in game)', ascending = True) .head (3)

combined = pd .concat ([top_hp, lightest], ignore_index = True)
combined [['Car', 'Layout', 'Weight (kg in game)', 'Power (hp in game)']]

# %% [markdown]

# Build a small lookup table and merge it onto the main DataFrame (.merge):

# %%

drivetrain_notes = pd .DataFrame ({
    'Layout': ['FR', 'MR', 'RR', 'FF'],
    'Balance_Note': [
        'Front-mid/front engine, rear drive',
        'Mid engine, balanced rotation',
        'Rear weight bias under braking',
        'Front weight bias, predictable grip'
    ]
})

merged = ls .merge (drivetrain_notes, on = 'Layout', how = 'left')
merged [['Car', 'Layout', 'Balance_Note']] .head (10)

# %% [markdown]

# Export a cleaned summary slice to CSV and JSON (without row index numbers):

# %%

summary_out = merged [['Car', 'Layout', 'Balance_Note', 'Power (hp in game)', 'Weight (kg in game)', 'Hp per ton']] .dropna ()
summary_out .to_csv ('cars_clean_summary.csv', index = False)
summary_out .head (5) .to_json ('cars_top5_sample.json', orient = 'records', indent = 2)

print ('Exported cars_clean_summary.csv and cars_top5_sample.json')


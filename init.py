
# prep.py
import pandas as pd

def load_cars (path: str = "Assetto_Corsa_Cars.csv") -> pd.DataFrame:
    ls = pd.read_csv (path)

    values = []
    for item in ls ["Displacement"]:

        if pd .isna (item):

            values .append(None)

            continue

        text = str(item).strip().lower()

        if "cm" in text:

            values .append (float (text .replace ("cm³", "") .replace (",", "") .strip ()))

        elif "l" in text:

            values .append (1000 * float (text .replace ("l", "") .replace (",", ".") .strip ()))

        else:

            values.append(None)

    ls["Displacement"] = pd.to_numeric(values)

    ls["Gears"] = ls["Transmission"].str.extract(r"(\d+)").astype(float)

    ls["Cylinders"] = ls["Engine"].str.extract(r"(\d+)").astype(float)

    ls["HP_Per_Liter"] = ls["Power (hp in game)"] / ls["Displacement"] * 1000

    return ls


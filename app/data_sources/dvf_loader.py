import pandas as pd
import numpy as np


class DVFLoader:

    def __init__(self, path: str):
        self.path = path
        self.df = None

    # -------------------------
    # LOAD RAW DVF
    # -------------------------
    def load(self):
        self.df = pd.read_csv(
            self.path,
            sep="|",
            encoding="latin-1",
            dtype=str,
            low_memory=False
        )

        self.df.columns = [c.strip() for c in self.df.columns]
        return self.df

    # -------------------------
    # CLEAN DATA
    # -------------------------
    def clean(self):
        df = self.df.copy()

        rename_map = {
            "No disposition": "transaction_id",
            "Date mutation": "date",
            "Valeur fonciere": "price",
            "Commune": "city",
            "Code postal": "postal_code",
            "Type local": "type_local",
            "Surface reelle bati": "surface"
        }

        df.rename(columns={k: v for k, v in rename_map.items() if k in df.columns}, inplace=True)

        # -------------------------
        # PRICE CLEANING
        # -------------------------
        if "price" in df.columns:
            df["price"] = (
                df["price"]
                .str.replace(",", ".", regex=False)
                .str.replace(" ", "", regex=False)
            )
            df["price"] = pd.to_numeric(df["price"], errors="coerce")

        # -------------------------
        # SURFACE CLEANING
        # -------------------------
        if "surface" in df.columns:
            df["surface"] = pd.to_numeric(df["surface"], errors="coerce")

        # -------------------------
        # DATE CLEANING
        # -------------------------
        if "date" in df.columns:
            df["date"] = pd.to_datetime(df["date"], dayfirst=True, errors="coerce")

        # -------------------------
        # FILTER BASIC ERRORS
        # -------------------------
        df = df[
            df["price"].notna() &
            df["surface"].notna() &
            (df["surface"] > 0) &
            (df["surface"] < 10000)
        ]

        # only residential assets
        if "type_local" in df.columns:
            df = df[df["type_local"].isin(["Maison", "Appartement"])]

        self.df = df
        return df

    # -------------------------
    # BUILD TRANSACTIONS
    # -------------------------
    def build_transactions(self):
        df = self.df.copy()

        # unique transaction key
        df["transaction_uid"] = (
            df["date"].astype(str)
            + "_"
            + df["city"].astype(str)
            + "_"
            + df["transaction_id"].astype(str)
            + "_"
            + df["price"].astype(str)
        )

        grouped = (
            df.sort_values("surface", ascending=False)
              .groupby("transaction_uid", as_index=False)
              .first()
        )

        grouped["price_m2"] = grouped["price"] / grouped["surface"]

        # remove extreme values
        grouped = grouped[
            (grouped["price_m2"] > 300) &
            (grouped["price_m2"] < 50000)
        ]

        self.df = grouped
        return grouped

    # -------------------------
    # GET COMPARABLES (IMPROVED)
    # -------------------------
    def get_comparables(self, city: str, type_local: str = None, surface: float = None, limit: int = 10):

        df = self.df.copy()

        # city filter
        df = df[df["city"].str.contains(city.upper(), na=False)]

        # type filter
        if type_local:
            df = df[df["type_local"] == type_local]

        # surface filter (VERY IMPORTANT)
        if surface:
            df = df[
                (df["surface"] >= surface * 0.8) &
                (df["surface"] <= surface * 1.2)
            ]

        # remove NaN
        df = df.dropna(subset=["price_m2"])

        # remove outliers
        df = df[
            (df["price_m2"] > 300) &
            (df["price_m2"] < 50000)
        ]

        # sort by proximity (surface similarity)
        if surface:
            df["distance"] = abs(df["surface"] - surface)
            df = df.sort_values("distance")

        return df.head(limit)

    # -------------------------
    # ESTIMATION ENGINE
    # -------------------------
    def estimate_value(self, surface: float, city: str, type_local: str = None):

        comps = self.get_comparables(city, type_local, surface)

        if comps.empty:
            return {
                "estimated_value": None,
                "error": "No comparables found"
            }

        # use MEDIAN (more robust than mean)
        price_m2 = comps["price_m2"].median()

        return {
            "estimated_value": float(round(price_m2 * surface, 2)),
            "avg_price_m2": float(round(price_m2, 2)),
            "nb_comparables": int(len(comps)),
            "min_price_m2": float(comps["price_m2"].min()),
            "max_price_m2": float(comps["price_m2"].max()),
            "std_price_m2": float(comps["price_m2"].std()) if len(comps) > 1 else 0.0,
            "comparables": comps.to_dict("records")
        }
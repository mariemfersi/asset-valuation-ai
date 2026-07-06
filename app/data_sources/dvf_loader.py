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

        # PRICE
        if "price" in df.columns:
            df["price"] = (
                df["price"]
                .str.replace(",", ".", regex=False)
                .str.replace(" ", "", regex=False)
            )
            df["price"] = pd.to_numeric(df["price"], errors="coerce")

        # SURFACE
        if "surface" in df.columns:
            df["surface"] = pd.to_numeric(df["surface"], errors="coerce")

        # DATE
        if "date" in df.columns:
            df["date"] = pd.to_datetime(df["date"], dayfirst=True, errors="coerce")

        # FILTER BASIC ERRORS
        df = df[
            df["price"].notna() &
            df["surface"].notna() &
            (df["surface"] > 0) &
            (df["surface"] < 10000)
        ]

        # residential only
        if "type_local" in df.columns:
            df = df[df["type_local"].isin(["Maison", "Appartement"])]

        self.df = df
        return df

    # -------------------------
    # BUILD TRANSACTIONS
    # -------------------------
    def build_transactions(self):
        df = self.df.copy()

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
    # SIMILARITY SCORE
    # -------------------------
    def compute_similarity_score(self, asset, row):
        score = 0.0

        # type match
        if asset.get("type") and row.get("type_local"):
            if asset["type"].lower() == str(row["type_local"]).lower():
                score += 0.4

        # city match
        if asset.get("city") and row.get("city"):
            if asset["city"].lower() in str(row["city"]).lower():
                score += 0.3

        # surface similarity
        if asset.get("surface") and row.get("surface"):
            try:
                diff = abs(asset["surface"] - row["surface"]) / max(asset["surface"], 1)
                score += max(0, 0.2 * (1 - diff))
            except:
                pass

        # price sanity
        if row.get("price_m2"):
            if 500 < row["price_m2"] < 20000:
                score += 0.1

        return score

    # -------------------------
    # GET COMPARABLES (NEW VERSION)
    # -------------------------
    def get_comparables(self, asset, limit=10):
        df = self.df.copy()

        df["score"] = df.apply(lambda row: self.compute_similarity_score(asset, row), axis=1)

        df = df[df["score"] > 0]

        df = df.sort_values("score", ascending=False)

        return df.head(limit)

    # -------------------------
    # ESTIMATION ENGINE
    # -------------------------
    def estimate_value(self, asset):

        comps = self.get_comparables(asset)

        if comps.empty:
            return {
                "estimated_value": None,
                "error": "No comparables found"
            }

        # weighted median (robust)
        price_m2 = np.average(comps["price_m2"], weights=comps["score"])

        surface = asset.get("surface", 100)

        return {
            "estimated_value": float(round(price_m2 * surface, 2)),
            "avg_price_m2": float(round(price_m2, 2)),
            "nb_comparables": int(len(comps)),
            "min_price_m2": float(comps["price_m2"].min()),
            "max_price_m2": float(comps["price_m2"].max()),
            "std_price_m2": float(comps["price_m2"].std()) if len(comps) > 1 else 0.0,
            "comparables": comps.to_dict("records")
        }
import numpy as np


class DVFEngine:

    def __init__(self, df, config):
        self.df = df
        self.config = config

    # -------------------------
    # SCORING
    # -------------------------
    def compute_similarity(self, asset, row):

        score = 0.0

        # TYPE MATCH
        if asset.get("type") and row.get("type_local"):
            if asset["type"].lower() == str(row["type_local"]).lower():
                score += 0.4

        # CITY MATCH
        if asset.get("city") and row.get("city"):
            if asset["city"].lower() in str(row["city"]).lower():
                score += 0.3

        # SURFACE SIMILARITY
        if asset.get("surface") and row.get("surface"):
            diff = abs(asset["surface"] - row["surface"]) / max(asset["surface"], 1)
            score += max(0, 0.2 * (1 - diff))

        # PRICE SANITY CHECK
        if row.get("price_m2"):
            if 500 < row["price_m2"] < 20000:
                score += 0.1

        return score

    # -------------------------
    # COMPARABLES
    # -------------------------
    def get_comparables(self, asset, limit=None):

        if limit is None:
            limit = self.config.COMPARABLES_LIMIT

        df = self.df.copy()

        df["score"] = df.apply(
            lambda row: self.compute_similarity(asset, row),
            axis=1
        )

        df = df[df["score"] > 0]

        df = df.sort_values("score", ascending=False)

        return df.head(limit)

    # -------------------------
    # ESTIMATION
    # -------------------------
    def estimate(self, asset):

        comps = self.get_comparables(asset)

        if comps.empty:
            return {
                "estimated_value": None,
                "error": "No comparables found"
            }

        price_m2 = comps["price_m2"].median()

        return {
            "estimated_value": float(price_m2 * asset["surface"]),
            "avg_price_m2": float(price_m2),
            "nb_comparables": int(len(comps)),
            "min_price_m2": float(comps["price_m2"].min()),
            "max_price_m2": float(comps["price_m2"].max())
        }
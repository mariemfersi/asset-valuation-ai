import numpy as np


class DVFEngine:

    def __init__(self, df, config):
        self.df = df.copy()
        self.config = config

    # -------------------------
    # SCORE AMÉLIORÉ
    # -------------------------
    def compute_similarity(self, asset, row):

        score = 0.0

        # TYPE
        if asset.get("type") and row.get("type_local"):
            if asset["type"].lower() == str(row["type_local"]).lower():
                score += 0.4

        # CITY
        if asset.get("city") and row.get("city"):
            if asset["city"].lower() in str(row["city"]).lower():
                score += 0.3

        # SURFACE
        if asset.get("surface") and row.get("surface"):
            diff = abs(asset["surface"] - row["surface"]) / max(asset["surface"], 1)
            score += max(0, 0.2 * (1 - diff))

        # PRICE SANITY
        if row.get("price_m2"):
            if 500 < row["price_m2"] < 20000:
                score += 0.1

        # YEAR BONUS (NEW)
        if "date" in row and row["date"] is not None:
            try:
                year = int(str(row["date"])[:4])
                if year >= 2023:
                    score += 0.1
            except:
                pass

        return score

    # -------------------------
    # COMPARABLES
    # -------------------------
    def get_comparables(self, asset, limit=None):

        if limit is None:
            limit = self.config.COMPARABLES_LIMIT

        df = self.df.copy()

        # FILTER BASIC OUTLIERS
        df = df[
            (df["price_m2"] > self.config.DVF_OUTLIER_MIN) &
            (df["price_m2"] < self.config.DVF_OUTLIER_MAX)
        ]

        # SCORE
        df["score"] = df.apply(lambda r: self.compute_similarity(asset, r), axis=1)

        df = df[df["score"] > 0]

        df = df.sort_values("score", ascending=False)

        return df.head(limit)

    # -------------------------
    # ESTIMATION (IMPROVED STABILITY)
    # -------------------------
    def estimate(self, asset):

        comps = self.get_comparables(asset)

        if comps.empty:
            return {
                "estimated_value": None,
                "error": "No comparables found"
            }

        # weighted median (NEW)
        weights = comps["score"]

        price_m2 = np.average(comps["price_m2"], weights=weights)

        std = comps["price_m2"].std()

        return {
            "estimated_value": float(price_m2 * asset["surface"]),
            "avg_price_m2": float(price_m2),
            "nb_comparables": int(len(comps)),
            "std_price_m2": float(std) if std == std else 0.0,
            "min_price_m2": float(comps["price_m2"].min()),
            "max_price_m2": float(comps["price_m2"].max())
        }
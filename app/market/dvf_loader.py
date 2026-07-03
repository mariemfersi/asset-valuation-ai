import pandas as pd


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

        # rename useful columns
        rename_map = {
            "No disposition": "transaction_id",
            "Date mutation": "date",
            "Valeur fonciere": "price",
            "Commune": "city",
            "Code postal": "postal_code",
            "Type local": "type_local",
            "Surface reelle bati": "surface"
        }

        for k, v in rename_map.items():
            if k in df.columns:
                df.rename(columns={k: v}, inplace=True)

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
        # BASIC FILTERS
        # -------------------------
        df = df[
            (df["price"].notna()) &
            (df["surface"].notna()) &
            (df["surface"] > 0) &
            (df["surface"] < 10000)  # Filter unrealistic surfaces
        ]

        # keep only real estate assets
        if "type_local" in df.columns:
            df = df[df["type_local"].isin(["Maison", "Appartement"])]

        self.df = df
        return df

    # -------------------------
    # BUILD TRANSACTIONS (IMPORTANT DVF STEP)
    # -------------------------
    def build_transactions(self):
        df = self.df.copy()

        # For each transaction, take the main property (Maison/Appartement with largest surface)
        # This avoids summing dependencies and duplicate rows
        grouped = df.sort_values("surface", ascending=False).groupby("transaction_id").agg({
            "price": "first",
            "city": "first",
            "postal_code": "first",
            "type_local": "first",
            "surface": "first"  # Take largest surface (main property)
        }).reset_index()

        grouped["price_m2"] = grouped["price"] / grouped["surface"]

        self.df = grouped
        return grouped

    # -------------------------
    # GET COMPARABLES
    # -------------------------
    def get_comparables(self, city: str, type_local: str = None, limit: int = 10):
        df = self.df.copy()

        df = df[df["city"].str.contains(city.upper(), na=False)]

        if type_local:
            df = df[df["type_local"] == type_local]

        df = df.dropna(subset=["price_m2"])
        df = df.sort_values("price_m2", ascending=False)

        return df.head(limit)

    # -------------------------
    # ESTIMATION ENGINE
    # -------------------------
    def estimate_value(self, surface: float, city: str, type_local: str = None):

        comps = self.get_comparables(city, type_local)

        if len(comps) == 0:
            return {
                "estimated_value": None,
                "error": "No comparables found"
            }

        avg_m2 = comps["price_m2"].mean()

        return {
            "estimated_value": round(avg_m2 * surface, 2),
            "avg_price_m2": round(avg_m2, 2),
            "nb_comparables": len(comps)
        }

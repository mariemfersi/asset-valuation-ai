
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.market.dvf_loader import DVFLoader


def run_test():
    print("🚀 START DVF TEST")

    # ⚠️ change le chemin selon ton fichier
    file_path = "data/dvf_2023.csv"

    loader = DVFLoader(file_path)

    # -------------------
    # LOAD
    # -------------------
    print("\n📥 loading DVF...")
    loader.load()
    print(loader.df.columns.tolist())

    # -------------------
    # CLEAN
    # -------------------
    print("\n🧹 cleaning data...")
    loader.clean()

    print(f"📊 rows after clean: {len(loader.df)}")

    # show sample
    print("\n📌 sample data:")
    print(loader.df.head(3))

    # -------------------
    # BUILD TRANSACTIONS
    # -------------------
    print("\n🔗 building transactions...")
    loader.build_transactions()

    print(f"📊 transactions: {len(loader.df)}")

    print("\n🏠 sample transactions:")
    print(loader.df.head(5))

    # -------------------
    # COMPARABLES
    # -------------------
    print("\n🏠 comparables test:")
    # Pick first city from data for testing
    test_city = loader.df["city"].iloc[0]
    comps = loader.get_comparables(test_city, "Maison")
    print(f"Testing with city: {test_city}")
    print(comps)

    # -------------------
    # ESTIMATION
    # -------------------
    print("\n💰 estimation test:")
    result = loader.estimate_value(
        surface=100,
        city=test_city,
        type_local="Maison"
    )

    print(result)

    print("\n✅ TEST COMPLETED")


if __name__ == "__main__":
    run_test()
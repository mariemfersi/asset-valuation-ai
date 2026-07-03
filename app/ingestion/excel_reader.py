import pandas as pd

def read_excel(file_path: str):
    """
    Lit un fichier Excel et retourne les données sous forme de liste de dictionnaires.
    """

    try:
        df = pd.read_excel(file_path)

        # nettoyage basique
        df = df.fillna("")

        data = df.to_dict(orient="records")

        return {
            "status": "success",
            "type": "excel",
            "records": data,
            "count": len(data)
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

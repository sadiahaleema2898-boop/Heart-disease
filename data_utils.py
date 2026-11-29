from pathlib import Path

import numpy as np
import pandas as pd


APP_DIR = Path(__file__).resolve().parent
DATASET_PATH = APP_DIR / "dataset.csv"


def load_uci_dataset() -> pd.DataFrame:
    if not DATASET_PATH.exists():
        raise FileNotFoundError("dataset.csv was not found.")
    return pd.read_csv(DATASET_PATH)


def make_demo_data() -> pd.DataFrame:
    rng = np.random.default_rng(42)
    row_count = 300
    data = pd.DataFrame(
        {
            "Age": rng.integers(29, 78, row_count),
            "Sex": rng.choice(["Female", "Male"], row_count),
            "Chest pain": rng.choice(
                ["Typical", "Atypical", "Non-anginal", "Asymptomatic"],
                row_count,
                p=[0.15, 0.25, 0.35, 0.25],
            ),
            "Resting BP": rng.integers(94, 201, row_count),
            "Cholesterol": rng.integers(126, 401, row_count),
            "Max heart rate": rng.integers(71, 203, row_count),
            "Exercise angina": rng.choice(["No", "Yes"], row_count),
        }
    )
    points = (
        (data["Age"] >= 55).astype(int)
        + (data["Resting BP"] >= 140).astype(int)
        + (data["Cholesterol"] >= 240).astype(int)
        + (data["Max heart rate"] < 130).astype(int)
        + (data["Exercise angina"] == "Yes").astype(int)
        + (data["Chest pain"] == "Asymptomatic").astype(int)
    )
    demo_flag = points + rng.integers(-1, 2, row_count) >= 3
    data["Demo group"] = np.where(demo_flag, "Group B", "Group A")
    return data

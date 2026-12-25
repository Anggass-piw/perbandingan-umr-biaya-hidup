"""Perhitungan rasio UMK terhadap biaya hidup bulanan per provinsi."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
COMPONENTS = ["kos_rp", "makan_rp", "transport_rp", "other_rp"]


def load_data():
    umk = pd.read_csv(ROOT / "data/umk_indonesia.csv")
    cost = pd.read_csv(ROOT / "data/living_cost.csv")
    df = umk.merge(cost, on=["province"], suffixes=("", "_cost"))
    df["biaya_hidup_rp"] = df[COMPONENTS].sum(axis=1)
    df["rasio"] = (df["umk_rp"] / df["biaya_hidup_rp"]).round(3)
    df["surplus_rp"] = (df["umk_rp"] - df["biaya_hidup_rp"]).round(0)
    df["status"] = df["rasio"].apply(lambda r: "Layak" if r >= 1.2 else ("Cukup" if r >= 1.0 else "Tidak Cukup"))
    return df


def ranking():
    df = load_data().sort_values("rasio", ascending=False).reset_index(drop=True)
    df.insert(0, "peringkat", df.index + 1)
    return df


if __name__ == "__main__":
    r = ranking()
    print("rasio nasional rata-rata (tertimbang): %.2f" % (r["umk_rp"].sum() / r["biaya_hidup_rp"].sum()))
    print(r[["peringkat", "province", "umk_rp", "biaya_hidup_rp", "rasio", "status"]].to_string(index=False))

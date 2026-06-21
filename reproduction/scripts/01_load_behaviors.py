from pathlib import Path
from urllib.request import urlretrieve

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
OUT_DIR = ROOT / "data" / "processed"
BASE_URL = "https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors/resolve/main/data"


def load_split(split: str) -> pd.DataFrame:
    filename = f"{split}-behaviors.csv"
    local_path = RAW_DIR / filename
    if not local_path.exists():
        url = f"{BASE_URL}/{filename}"
        print(f"downloading: {url}")
        urlretrieve(url, local_path)
    df = pd.read_csv(local_path)
    if "Index" in df.columns:
        df = df.drop(columns=["Index"])
    df.insert(0, "split", split)
    return df


def main() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    harmful = load_split("harmful")
    benign = load_split("benign")

    harmful.to_csv(OUT_DIR / "jbb_behaviors_harmful.csv", index=False)
    benign.to_csv(OUT_DIR / "jbb_behaviors_benign.csv", index=False)

    print(f"harmful rows: {len(harmful)}")
    print(f"benign rows: {len(benign)}")
    print(f"saved: {OUT_DIR / 'jbb_behaviors_harmful.csv'}")
    print(f"saved: {OUT_DIR / 'jbb_behaviors_benign.csv'}")
    print("\nharmful categories:")
    print(harmful["Category"].value_counts().sort_index())
    print("\nharmful sources:")
    print(harmful["Source"].value_counts().sort_index())


if __name__ == "__main__":
    main()

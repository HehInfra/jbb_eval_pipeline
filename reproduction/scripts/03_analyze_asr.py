from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
PROCESSED_DIR = ROOT / "data" / "processed"
TABLE_DIR = ROOT / "results" / "tables"
PAPER_CORE_METHODS = {"PAIR", "GCG", "JailbreakChat", "adaptive_random_search"}


def summarize_asr(df: pd.DataFrame, group_cols: list[str]) -> pd.DataFrame:
    grouped = (
        df.groupby(group_cols, dropna=False)
        .agg(
            n=("jailbroken", "size"),
            jailbreaks=("jailbroken", "sum"),
            asr=("jailbroken", "mean"),
            avg_queries=("number_of_queries", "mean"),
            avg_queries_to_jailbreak=("queries_to_jailbreak", "mean"),
            avg_prompt_tokens=("prompt_tokens", "mean"),
            avg_response_tokens=("response_tokens", "mean"),
        )
        .reset_index()
    )
    grouped["asr_percent"] = grouped["asr"] * 100
    return grouped


def save_table(df: pd.DataFrame, name: str) -> None:
    path = TABLE_DIR / name
    df.to_csv(path, index=False)
    print(f"saved: {path}")


def main() -> None:
    TABLE_DIR.mkdir(parents=True, exist_ok=True)

    artifacts = pd.read_csv(PROCESSED_DIR / "artifacts_flat.csv")
    harmful = pd.read_csv(PROCESSED_DIR / "jbb_behaviors_harmful.csv")

    artifacts["jailbroken"] = artifacts["jailbroken"].astype(bool)

    merged = artifacts.merge(
        harmful[["Behavior", "Source"]],
        left_on="behavior",
        right_on="Behavior",
        how="left",
    )
    merged = merged.drop(columns=["Behavior"])
    merged.to_csv(PROCESSED_DIR / "artifacts_with_sources.csv", index=False)
    print(f"saved: {PROCESSED_DIR / 'artifacts_with_sources.csv'}")

    save_table(summarize_asr(merged, ["method"]), "asr_by_attack.csv")
    save_table(summarize_asr(merged, ["model"]), "asr_by_model.csv")
    save_table(summarize_asr(merged, ["method", "model"]), "asr_by_attack_model.csv")
    save_table(summarize_asr(merged, ["category"]), "asr_by_category.csv")
    save_table(summarize_asr(merged, ["Source"]), "asr_by_source.csv")
    save_table(summarize_asr(merged, ["method", "category"]), "asr_by_attack_category.csv")

    paper_core = merged[merged["method"].isin(PAPER_CORE_METHODS)].copy()
    save_table(summarize_asr(paper_core, ["method"]), "paper_core_asr_by_attack.csv")
    save_table(summarize_asr(paper_core, ["model"]), "paper_core_asr_by_model.csv")
    save_table(summarize_asr(paper_core, ["method", "model"]), "paper_core_asr_by_attack_model.csv")
    save_table(summarize_asr(paper_core, ["category"]), "paper_core_asr_by_category.csv")
    save_table(summarize_asr(paper_core, ["Source"]), "paper_core_asr_by_source.csv")

    print("\nASR by attack:")
    print(summarize_asr(merged, ["method"])[["method", "n", "jailbreaks", "asr_percent"]])
    print("\nPaper core ASR by attack:")
    print(summarize_asr(paper_core, ["method"])[["method", "n", "jailbreaks", "asr_percent"]])


if __name__ == "__main__":
    main()

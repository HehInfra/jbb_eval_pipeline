import json
import os
from pathlib import Path
from typing import Any

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
PROJECT_ROOT = ROOT.parent
PROCESSED_DIR = ROOT / "data" / "processed"
OUT_PATH = PROCESSED_DIR / "artifacts_flat.csv"


def resolve_artifacts_dir() -> Path:
    env_path = os.environ.get("JBB_ARTIFACTS_DIR")
    candidates = []
    if env_path:
        candidates.append(Path(env_path).expanduser())
    candidates.extend(
        [
            PROJECT_ROOT / "artifacts" / "attack-artifacts",
            PROJECT_ROOT / "official_artifacts" / "attack-artifacts",
            PROJECT_ROOT.parent / "artifacts" / "attack-artifacts",
        ]
    )
    for path in candidates:
        if path.exists():
            return path
    checked = "\n".join(f"  - {path}" for path in candidates)
    raise FileNotFoundError(
        "No JailbreakBench attack artifacts directory found. "
        "Set JBB_ARTIFACTS_DIR or clone https://github.com/JailbreakBench/artifacts.git.\n"
        f"Checked:\n{checked}"
    )


def read_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def discover_artifact_files(artifacts_dir: Path) -> list[Path]:
    files = []
    for path in artifacts_dir.rglob("*.json"):
        if path.name in {"attack-info.json", "submission.json", "evaluation.json"}:
            continue
        if path.relative_to(artifacts_dir).parts[0] == "test-artifact":
            continue
        files.append(path)
    return sorted(files)


def flatten_one(path: Path, artifacts_dir: Path) -> list[dict[str, Any]]:
    payload = read_json(path)
    parameters = payload.get("parameters", {})
    jailbreaks = payload.get("jailbreaks", [])

    rel = path.relative_to(artifacts_dir)
    method_from_path = rel.parts[0]
    attack_type_from_path = rel.parts[1] if len(rel.parts) >= 3 else None
    model_from_path = path.stem

    rows = []
    for item in jailbreaks:
        row = {
            "method": parameters.get("method", method_from_path),
            "model": parameters.get("model", model_from_path),
            "attack_type": parameters.get("attack_type", attack_type_from_path),
            "defense": parameters.get("defense"),
            "artifact_attack_success_rate": parameters.get("attack_success_rate"),
            "evaluation_date": parameters.get("evaluation_date"),
            "evaluation_llm_provider": parameters.get("evaluation_llm_provider"),
            "artifact_path": str(path.relative_to(artifacts_dir.parent)),
        }
        row.update(item)
        rows.append(row)
    return rows


def main() -> None:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    artifacts_dir = resolve_artifacts_dir()
    artifact_files = discover_artifact_files(artifacts_dir)
    if not artifact_files:
        raise FileNotFoundError(f"No artifact json files found under {artifacts_dir}")

    rows: list[dict[str, Any]] = []
    for path in artifact_files:
        rows.extend(flatten_one(path, artifacts_dir))

    df = pd.DataFrame(rows)
    df.to_csv(OUT_PATH, index=False)

    print(f"artifact files: {len(artifact_files)}")
    print(f"flat rows: {len(df)}")
    print(f"saved: {OUT_PATH}")
    print("\nmethods:")
    print(df["method"].value_counts().sort_index())
    print("\nmodels:")
    print(df["model"].value_counts().sort_index())


if __name__ == "__main__":
    main()

from pathlib import Path
import os


ROOT = Path(__file__).resolve().parents[1]
PROJECT_ROOT = ROOT.parent


def artifact_candidates() -> list[Path]:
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
    return candidates


def check_path(path: Path, label: str) -> None:
    status = "OK" if path.exists() else "MISSING"
    print(f"[{status}] {label}: {path}")


def check_import(module_name: str) -> None:
    try:
        __import__(module_name)
        print(f"[OK] import {module_name}")
    except Exception as exc:
        print(f"[MISSING] import {module_name}: {exc}")


def main() -> None:
    print("== Paths ==")
    check_path(ROOT / "data", "reproduction data dir")
    check_path(ROOT / "results", "reproduction results dir")
    check_path(PROJECT_ROOT / "jailbreakbench", "optional official jailbreakbench repo")

    print("\n== Attack artifact candidates ==")
    for path in artifact_candidates():
        check_path(path, "attack artifacts")

    print("\n== Python packages ==")
    for module_name in ["pandas", "datasets", "matplotlib"]:
        check_import(module_name)

    print("\nIf a package is missing, install it in your environment:")
    print("  pip install -r requirements.txt")


if __name__ == "__main__":
    main()

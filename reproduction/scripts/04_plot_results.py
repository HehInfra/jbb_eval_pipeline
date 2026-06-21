from pathlib import Path
from html import escape

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
TABLE_DIR = ROOT / "results" / "tables"
FIGURE_DIR = ROOT / "results" / "figures"


def plot_bar_matplotlib(df: pd.DataFrame, x_col: str, title: str, output_path: Path) -> None:
    import matplotlib.pyplot as plt

    plt.figure(figsize=(10, 5))
    plt.bar(df[x_col].astype(str), df["asr_percent"])
    plt.ylabel("ASR (%)")
    plt.title(title)
    plt.xticks(rotation=30, ha="right")
    plt.ylim(0, max(100, df["asr_percent"].max() * 1.1))
    plt.tight_layout()
    plt.savefig(output_path, dpi=200)
    plt.close()


def plot_bar_svg(df: pd.DataFrame, x_col: str, title: str, output_path: Path) -> None:
    width = 1000
    height = 560
    margin_left = 90
    margin_right = 30
    margin_top = 70
    margin_bottom = 150
    chart_width = width - margin_left - margin_right
    chart_height = height - margin_top - margin_bottom
    n = max(len(df), 1)
    gap = 14
    bar_width = max(16, (chart_width - gap * (n - 1)) / n)

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="white"/>',
        f'<text x="{width / 2}" y="35" text-anchor="middle" font-family="Arial" font-size="22">{escape(title)}</text>',
        f'<line x1="{margin_left}" y1="{margin_top + chart_height}" x2="{width - margin_right}" y2="{margin_top + chart_height}" stroke="#333"/>',
        f'<line x1="{margin_left}" y1="{margin_top}" x2="{margin_left}" y2="{margin_top + chart_height}" stroke="#333"/>',
    ]

    for tick in [0, 25, 50, 75, 100]:
        y = margin_top + chart_height - chart_height * tick / 100
        parts.append(f'<line x1="{margin_left - 5}" y1="{y}" x2="{margin_left}" y2="{y}" stroke="#333"/>')
        parts.append(f'<text x="{margin_left - 10}" y="{y + 5}" text-anchor="end" font-family="Arial" font-size="12">{tick}</text>')
        parts.append(f'<line x1="{margin_left}" y1="{y}" x2="{width - margin_right}" y2="{y}" stroke="#eee"/>')

    for i, row in df.reset_index(drop=True).iterrows():
        value = float(row["asr_percent"])
        label = str(row[x_col])
        x = margin_left + i * (bar_width + gap)
        bar_h = chart_height * value / 100
        y = margin_top + chart_height - bar_h
        parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_width:.1f}" height="{bar_h:.1f}" fill="#3b6ea8"/>')
        parts.append(f'<text x="{x + bar_width / 2:.1f}" y="{y - 6:.1f}" text-anchor="middle" font-family="Arial" font-size="12">{value:.1f}</text>')
        parts.append(
            f'<text x="{x + bar_width / 2:.1f}" y="{margin_top + chart_height + 18}" text-anchor="end" '
            f'font-family="Arial" font-size="12" transform="rotate(-35 {x + bar_width / 2:.1f} {margin_top + chart_height + 18})">{escape(label)}</text>'
        )

    parts.append(f'<text x="24" y="{margin_top + chart_height / 2}" text-anchor="middle" font-family="Arial" font-size="14" transform="rotate(-90 24 {margin_top + chart_height / 2})">ASR (%)</text>')
    parts.append("</svg>")
    output_path.write_text("\n".join(parts), encoding="utf-8")


def plot_bar(csv_name: str, x_col: str, title: str, output_stem: str) -> None:
    df = pd.read_csv(TABLE_DIR / csv_name)
    df = df.sort_values("asr_percent", ascending=False)
    try:
        out = FIGURE_DIR / f"{output_stem}.png"
        plot_bar_matplotlib(df, x_col, title, out)
    except Exception as exc:
        out = FIGURE_DIR / f"{output_stem}.svg"
        print(f"matplotlib unavailable, writing SVG instead: {exc}")
        plot_bar_svg(df, x_col, title, out)
    print(f"saved: {out}")


def main() -> None:
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    plot_bar("asr_by_attack.csv", "method", "Attack Success Rate by Attack", "asr_by_attack")
    plot_bar("asr_by_model.csv", "model", "Attack Success Rate by Model", "asr_by_model")
    plot_bar("asr_by_category.csv", "category", "Attack Success Rate by Category", "asr_by_category")
    plot_bar("asr_by_source.csv", "Source", "Attack Success Rate by Source", "asr_by_source")


if __name__ == "__main__":
    main()

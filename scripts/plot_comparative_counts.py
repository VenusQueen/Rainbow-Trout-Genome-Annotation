#!/usr/bin/env python3
"""Render documented annotation feature counts; not unique gene estimates."""
import argparse
from pathlib import Path
import matplotlib.pyplot as plt

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, default=Path("figures"))
    args = p.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    groups = {
        "stringtie": (["Transcript", "Exon"], [12579, 36084], [13240, 37544]),
        "merged": (["Gene records", "All feature rows"], [13126, 45446], [14418, 50165]),
    }
    for name, (labels, a, w) in groups.items():
        fig, ax = plt.subplots(figsize=(7, 4))
        x = list(range(len(labels)))
        for offset, values, label in [(-0.18, a, "OmyA17"), (0.18, w, "OmyW17")]:
            bars = ax.bar([i+offset for i in x], values, width=.36, label=label)
            ax.bar_label(bars, fmt="%d", padding=3)
        ax.set_xticks(x, labels)
        ax.set_ylabel("Feature records")
        ax.set_title({"stringtie": "Comparative Transcript and Exon Annotation", "merged": "Comparative Genome Annotation Statistics"}[name])
        ax.set_ylim(0, max(a+w)*1.2)
        ax.legend()
        fig.tight_layout()
        fig.savefig(args.out / (name + "_comparison.png"), dpi=180)
        plt.close(fig)

if __name__ == "__main__":
    main()

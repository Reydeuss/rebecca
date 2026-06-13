import sys
from collections import defaultdict
from typing import List, Dict
import numpy as np

def print_clusters(stories: List[Dict], labels: np.ndarray) -> None:
    """Print each cluster's best story (by score) and its other members to stdout."""
    groups = defaultdict(list)
    for idx, label in enumerate(labels):
        groups[label].append((stories[idx]['title'], stories[idx]['score']))

    sys.stdout.write("\n=== Semantic Groups (TF-IDF + DBSCAN) ===\n\n")
    for label, group in groups.items():
        if label == -1:
            sys.stdout.write("🔹 Unique stories (no cluster):\n")
            for title, score in group:
                sys.stdout.write(f"   {title} ({score})\n")
            sys.stdout.write("\n")
            continue

        best = max(group, key=lambda x: x[1])
        sys.stdout.write(f"📌 {best[0]} (score {best[1]})\n")
        if len(group) > 1:
            for title, score in group:
                if title != best[0]:
                    sys.stdout.write(f"   ↳ {title} ({score})\n")
        sys.stdout.write("\n")
    sys.stdout.flush()  # ensure everything is written

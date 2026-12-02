#!/usr/bin/env python3
"""Build the full Boolean lattice of the eight RToC books.

The base book graph has 8 nodes and 28 pairwise edges. This script expands it
into every subset of the eight books: 2^8 = 256 nodes, including the empty set.
Edges are cover relations: one book added or removed. There are 8 * 2^7 = 1,024
of them.
"""

from __future__ import annotations

import json
import math
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent
GRAPH = ROOT / "book-graph.json"
OUT = ROOT / "book-combinatorics.json"

SHORT = {
    "bible": "Bible",
    "quran": "Quran",
    "tripitaka": "Tripitaka",
    "gita": "Gita",
    "avesta": "Avesta",
    "edda": "Edda",
    "popol": "Popol Vuh",
    "tao": "Tao",
}


def make_id(books: list[str], order: dict[str, int]) -> str:
    if not books:
        return "empty"
    return "+".join(sorted(books, key=order.__getitem__))


def main() -> None:
    graph = json.loads(GRAPH.read_text())
    nodes = graph["nodes"]
    ids = [node["id"] for node in nodes]
    order = {book_id: index for index, book_id in enumerate(ids)}
    if len(ids) != 8:
        raise SystemExit(f"expected 8 base books, found {len(ids)}")

    base_books = [
        {
            "id": node["id"],
            "label": SHORT.get(node["id"], node["book"]),
            "book": node["book"],
            "carrier": node["carrier"],
        }
        for node in nodes
    ]

    subsets = []
    for size in range(len(ids) + 1):
        for combo in combinations(ids, size):
            books = list(combo)
            subsets.append(
                {
                    "id": make_id(books, order),
                    "rank": size,
                    "books": books,
                    "label": "∅" if not books else " + ".join(SHORT.get(b, b) for b in books),
                }
            )

    covers = []
    by_id = {subset["id"]: subset for subset in subsets}
    for subset in subsets:
        if subset["rank"] == len(ids):
            continue
        for book in ids:
            if book in subset["books"]:
                continue
            target_books = subset["books"] + [book]
            target = make_id(target_books, order)
            covers.append(
                {
                    "source": subset["id"],
                    "target": target,
                    "added": book,
                }
            )

    ordered_selections = sum(
        math.perm(len(ids), size) for size in range(len(ids) + 1)
    )
    payload = {
        "title": "RToC Book Combinatorics",
        "principle": (
            "A pair is a scene. A subset is a jurisdiction. The empty set is the "
            "unindexed. Adding or removing one book changes the reading."
        ),
        "base_books": base_books,
        "counts": {
            "base_books": len(ids),
            "all_subsets": 2 ** len(ids),
            "nonempty_subsets": 2 ** len(ids) - 1,
            "empty_set": 1,
            "by_size": {
                str(size): math.comb(len(ids), size)
                for size in range(len(ids) + 1)
            },
            "cover_relations": len(covers),
            "ordered_selections_including_empty": ordered_selections,
            "ordered_selections_nonempty": ordered_selections - 1,
            "full_orderings": math.factorial(len(ids)),
        },
        "subsets": subsets,
        "covers": covers,
    }

    OUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {OUT}")
    print(f"subsets: {len(subsets)}")
    print(f"covers: {len(covers)}")
    print(f"by size: {payload['counts']['by_size']}")


if __name__ == "__main__":
    main()

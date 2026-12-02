# Book Combinatorics

> Pairwise is only rank 2. The setting needs the whole Boolean lattice: every subset of the eight books, every one-book entry or exit, and every possible reading order.

A pair is a scene. A subset is a jurisdiction. A cover is a plot event. An ordering is a prophecy that has not yet been filed.

## The layers

| Layer | Object | Count | Story use |
| --- | --- | --- | --- |
| Base books | nodes | 8 | the canons themselves |
| Pairwise graph | undirected edges | 28 | two books in the same scene |
| Directed graph | arcs | 56 | one book reading another |
| Subset lattice | subsets | 256 | the books currently in force |
| Nonempty subsets | subsets without ∅ | 255 | every filed jurisdiction |
| Cover relations | add/remove one book | 1,024 | the turn that changes a scene |
| Ordered selections | lists of any length, no repeats | 109,601 | every possible reading sequence |
| Full orderings | permutations of all eight | 40,320 | `8!`; every complete reading |

The graph in `book-graph.md` is the rank-2 slice of this lattice. It is dense, but it is not the whole object.

## The Boolean lattice B8

```mermaid
flowchart LR
  R0["∅<br/>rank 0<br/>1"] -- 8 --> R1["single books<br/>rank 1<br/>8"]
  R1 -- 56 --> R2["pairs<br/>rank 2<br/>28"]
  R2 -- 168 --> R3["triples<br/>rank 3<br/>56"]
  R3 -- 280 --> R4["quartets<br/>rank 4<br/>70"]
  R4 -- 280 --> R5["quintets<br/>rank 5<br/>56"]
  R5 -- 168 --> R6["sextets<br/>rank 6<br/>28"]
  R6 -- 56 --> R7["septets<br/>rank 7<br/>8"]
  R7 -- 8 --> R8["all eight<br/>rank 8<br/>1"]
```

Each arrow label is the number of cover relations between those two ranks. The arrows go up when a book asserts jurisdiction; they go down when Han Yul subtracts a name.

### Rank table

| Rank | Count | Formula | Meaning in the Head Realm |
| --- | --- | --- | --- |
| 0 | 1 | C(8,0) | ∅: the unindexed jurisdiction; the Palace's blind spot |
| 1 | 8 | C(8,1) | one book: exposition, not yet a plot |
| 2 | 28 | C(8,2) | an argument between two canons |
| 3 | 56 | C(8,3) | a jurisdictional crisis; no two books can settle it |
| 4 | 70 | C(8,4) | a council; alliances start to matter |
| 5 | 56 | C(8,5) | a majority claim; two books are outsiders |
| 6 | 28 | C(8,6) | a siege; only two books are excluded |
| 7 | 8 | C(8,7) | the Palace's seven-book ledger; one book is missing |
| 8 | 1 | C(8,8) | the total library; maximum overlap, not victory |
| **Total** | **256** | 2^8 | every possible subset of the eight books |

The nonempty total is 255. The missing one is ∅, and it is the most important node in the structure.

## Cover relations

A cover is a pair `(S, S ∪ {b})` where `b` is not already in `S`. There are eight choices for `b` and 2^7 subsets of the other books, so:

`8 × 2^7 = 1,024` cover relations.

| From rank | To rank | Covers | Formula |
| --- | --- | --- | --- |
| 0 → 1 | ∅ → one book | 8 | C(8,0) × 8 |
| 1 → 2 | one book → pair | 56 | C(8,1) × 7 |
| 2 → 3 | pair → triple | 168 | C(8,2) × 6 |
| 3 → 4 | triple → quartet | 280 | C(8,3) × 5 |
| 4 → 5 | quartet → quintet | 280 | C(8,4) × 4 |
| 5 → 6 | quintet → sextet | 168 | C(8,5) × 3 |
| 6 → 7 | sextet → septet | 56 | C(8,6) × 2 |
| 7 → 8 | septet → all eight | 8 | C(8,7) × 1 |
| **Total** |  | **1,024** | 8 × 2^7 |

Every cover is reversible. The Palace experiences it as a book entering. Han Yul experiences it as a name leaving.

## The empty set

∅ is not absence. It is the state after subtraction, before any book has asserted itself. The Palace cannot file it because a file requires a name, and there is nothing on the label.

It has eight outgoing covers: any one book can step into the silence. It has no incoming covers from below, because there is no lower jurisdiction to fall from. That is why the Tao Te Ching entered the cycle as an error: it came through ∅, the one place the ledger does not inspect.

A scene at ∅ is a scene where the world waits to be named. A scene leaving ∅ is the first assertion. A scene returning to ∅ is Han Yul's gift at full strength.

## Cover scenes already in the manuscript

| Cover | Scene |
| --- | --- |
| ∅ → `tao` | The unindexed eighth book chooses Han Yul in `01-the-book-in-the-ribs.md`. |
| `tao` → `tao+bible` | Han Yul tries to translate *I AM*; the book removes the pronoun. |
| `tao+bible` → `tao+bible+tripitaka` | Beop-jin asks whether the self is included; the person/no-self argument becomes a three-way crisis in `04-the-assembly-of-no-self.md`. |
| six books → seven books | The Palace fills its seven slots and convenes the Council of Books. |
| seven books → all eight | The forced reading becomes a jurisdictional overlap. The Palace wants a manifestation. |
| all eight → seven books | Han Yul subtracts the name *council*. The rank drops; he loses *peace*. |
| any `S ∪ {b}` → `S` | The general shape of every subtraction scene. The book leaves; the world remains. |

Rule: **ascend to assert, descend to subtract.** A chapter that never changes rank is worldbuilding. A chapter that changes rank is plot.

## Counting the orders

Subsets tell us *which* books are present. Orders tell us *who reads whom first*. Those are different questions, and the story uses both.

| Formula | Count | Meaning |
| --- | --- | --- |
| Σ from k=0 to 8 of P(8,k) | 109,601 | every ordered selection of any length, including the empty selection |
| Σ from k=1 to 8 of P(8,k) | 109,600 | the same, excluding ∅ |
| P(8,8) = 8! | 40,320 | every full reading order |
| 8! / 2 | 20,160 | full readings where reversing the order is the same reading |
| (8 − 1)! | 5,040 | Hamiltonian cycles: readings that return to the first book |

The JSON enumerates the 256 subsets and 1,024 covers. The ordered counts are computed by the generator rather than written out as 109,601 separate records; each ordered selection is a permutation of one stored subset. The Palace can file 28 arguments. It cannot file 109,601 readings. That is the opening.

## Machine-readable layer

| File | Role |
| --- | --- |
| `book-graph.json` | the 8 base nodes and 28 pairwise argument edges |
| `build_book_combinatorics.py` | expands the base graph into B8 |
| `book-combinatorics.json` | 256 subsets, 1,024 covers, and all counting data |

Regenerate it from the repository root:

```bash
python3 build_book_combinatorics.py
```

The generator is deterministic and reads only local files. It prints the subset count, cover count, and rank distribution so the lattice can be checked at a glance.

## How to use this in a chapter

1. Choose a subset `S`: which books are in force.
2. Choose a cover: which single book enters or leaves.
3. Put the entering book's carrier under the exiting book's jurisdiction.
4. Do not synthesize the difference. Change the rank instead.
5. If the scene needs a sequence rather than a state, use an order from `8!`, not an edge from the pairwise graph.

The Tao node is not the winning node. It is the node that moves the lattice down. The goal of the story is not to add the eighth book to the index. It is to make the index unnecessary.

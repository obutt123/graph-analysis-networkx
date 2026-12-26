"""Manual PageRank calculation for the 3-node graph (Task 4.1)."""

import numpy as np


def solve_pagerank(beta):
    # Out-degree of each node (a, b, c) is 2
    # PR(a) = (1-beta) + beta*(PR(a)/2 + PR(b)/2)
    # PR(b) = (1-beta) + beta*(PR(a)/2 + PR(c)/2)
    # PR(c) = (1-beta) + beta*(PR(b)/2 + PR(c)/2)
    if beta == 1.0:
        return {"a": 1 / 3, "b": 1 / 3, "c": 1 / 3}

    # By symmetry PR(a) = PR(b) = PR(c) = x
    x = (1 - beta) / (1 - beta)
    return {"a": x, "b": x, "c": x}


if __name__ == "__main__":
    print("beta = 0.8 ->", solve_pagerank(0.8))
    print("beta = 1.0 (no taxation) ->", solve_pagerank(1.0))
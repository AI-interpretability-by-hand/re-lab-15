"""15 · Examples a sparse feature misses"""
import json
import math
import argparse
from random import Random


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def unit(v):
    length = math.sqrt(dot(v, v))
    if length <= 1e-12:
        raise ValueError("A direction needs nonzero length")
    return [x/length for x in v]


def lab15(rng):
    """Compare feature recall with a two-feature and a random probe.

    Uniform angles and normalized Gaussian pairs have the same distribution
    on the circle. This script samples angles with Python's Random, producing
    an independent set of draws from the NumPy experiment in Chapter 15.
    """
    words = 'axe ant ago art ash arc sky oak bay sea dog cat'.split()
    f = [.9, .8, .7, .6, 0, 0, .3, .1, 0, 0, 0, 0]
    g = [0, 0, 0, 0, .8, .9, 0, 0, 0, 0, 0, 0]
    def audit(w, t=.35):
        # TODO pred · See README.md for the exercise.
        pred = todo("pred")
        tp = sum(p and word.startswith('a') for p, word in zip(pred, words))
        return dict(tp=tp, fp=sum(pred)-tp, fn=6-tp)
    hits = 0
    for _ in range(100):
        a = rng.random()*math.tau
        hits += audit([math.cos(a), math.sin(a)]) == dict(tp=6, fp=0, fn=0)
    return dict(high=audit([1, 0]), low=audit([1, 0], .25),
                joint=audit(unit([1, 1])), random_hits_in_100=hits)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=8)
    args = parser.parse_args()
    result = lab15(Random(args.seed))
    print(json.dumps(result, indent=2, allow_nan=False))

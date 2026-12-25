# Set Cover Blitz: minimum subsets, exact branch and bound.
import sys
sys.setrecursionlimit(10000)

def solve_one(U, masks):
    full = (1 << U) - 1
    # dedupe, drop empty, drop dominated (subset of another)
    masks = list({m for m in masks if m})
    if not masks:
        return -1
    union = 0
    for m in masks:
        union |= m
    if union != full:
        return -1
    masks.sort(key=lambda m: -m.bit_count())
    kept = []
    for m in masks:
        if any(m & ~k == 0 for k in kept):
            continue
        kept.append(m)
    masks = kept
    # greedy upper bound
    uncovered = full
    best = 0
    while uncovered:
        m = max(masks, key=lambda x: (x & uncovered).bit_count())
        uncovered &= ~m
        best += 1
    # element -> covering masks
    cover = [[] for _ in range(U)]
    for m in masks:
        x = m
        while x:
            b = x & -x
            cover[b.bit_length() - 1].append(m)
            x ^= b
    seen = {}

    def dfs(uncovered, depth):
        nonlocal best
        if not uncovered:
            if depth < best:
                best = depth
            return
        if depth + 1 >= best:
            return
        prev = seen.get(uncovered)
        if prev is not None and prev <= depth:
            return
        seen[uncovered] = depth
        # lower bound: ceil(uncovered / max new coverage)
        max_new = 0
        for m in masks:
            c = (m & uncovered).bit_count()
            if c > max_new:
                max_new = c
        if depth + -(-uncovered.bit_count() // max_new) >= best:
            return
        # branch on uncovered element with fewest covering sets
        chosen = None
        x = uncovered
        while x:
            b = x & -x
            e = b.bit_length() - 1
            opts = cover[e]
            if chosen is None or len(opts) < len(chosen):
                chosen = opts
                if len(opts) <= 2:
                    break
            x ^= b
        for m in sorted(chosen, key=lambda m: -(m & uncovered).bit_count()):
            dfs(uncovered & ~m, depth + 1)

    dfs(full, 0)
    return best

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    t = next(it)
    out = []
    for _ in range(t):
        try:
            U = next(it); M = next(it)
        except StopIteration:
            break
        masks = []
        for _ in range(M):
            k = next(it, 0)
            mask = 0
            for _ in range(k):
                mask |= 1 << next(it)
            masks.append(mask)
        out.append(str(solve_one(U, masks)))
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))

if __name__ == "__main__":
    main()

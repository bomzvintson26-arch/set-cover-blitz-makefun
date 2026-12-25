import os, sys
sys.setrecursionlimit(10000)

def solve(u, masks):
    full = (1 << u) - 1 if u else 0
    if not full:
        return 0
    union = 0
    for m in masks:
        union |= m & full
    if union != full:
        return -1
    seen = {}
    for i, m in enumerate(masks):
        m &= full
        if m and m not in seen:
            seen[m] = i
    items = list(seen.items())
    items = [(m, i) for m, i in items if not any(m != n and m & n == m for n, _ in items)]
    items.sort(key=lambda x: -x[0].bit_count())
    cover = [[] for _ in range(u)]
    co = [0] * u
    for m, i in items:
        x = m
        while x:
            b = x & -x
            e = b.bit_length() - 1
            cover[e].append((m, i))
            co[e] |= m
            x ^= b
    unc, best = full, 0
    while unc:
        m, i = max(items, key=lambda x: (x[0] & unc).bit_count())
        best += 1
        unc &= ~m
    def packing(unc):
        c = 0
        while unc:
            be, bv = -1, 10 ** 9
            x = unc
            while x:
                b = x & -x
                e = b.bit_length() - 1
                v = (co[e] & unc).bit_count()
                if v < bv:
                    bv, be = v, e
                    if v == 1:
                        break
                x ^= b
            c += 1
            unc &= ~co[be]
        return c
    lb = packing(full)
    failed = {}
    def dfs(unc, depth, limit):
        if not unc:
            return True
        rem = limit - depth
        if rem <= 0 or failed.get(unc, -1) >= rem:
            return False
        if packing(unc) > rem:
            failed[unc] = max(failed.get(unc, -1), rem)
            return False
        maxgain = max((m & unc).bit_count() for m, _ in items)
        if (unc.bit_count() + maxgain - 1) // maxgain > rem:
            failed[unc] = max(failed.get(unc, -1), rem)
            return False
        bc = None
        x = unc
        while x:
            b = x & -x
            e = b.bit_length() - 1
            if bc is None or len(cover[e]) < len(bc):
                bc = cover[e]
                if len(bc) <= 1:
                    break
            x ^= b
        for m, i in sorted(bc, key=lambda x: -(x[0] & unc).bit_count()):
            if dfs(unc & ~m, depth + 1, limit):
                return True
        failed[unc] = max(failed.get(unc, -1), rem)
        return False
    for limit in range(lb, best):
        failed.clear()
        if dfs(full, 0, limit):
            return limit
    return best

def main():
    with open('/input/instance.txt', 'r') as f:
        data = list(map(int, f.read().split()))
    it = iter(data)
    t = next(it, 0)
    out = []
    for _ in range(t):
        u = next(it); m = next(it)
        masks = []
        for _ in range(m):
            k = next(it)
            mask = 0
            for _ in range(k):
                mask |= 1 << next(it)
            masks.append(mask)
        out.append(str(solve(u, masks)))
    os.makedirs('/output', exist_ok=True)
    with open('/output/answer.txt', 'w') as f:
        f.write('\n'.join(out) + ('\n' if out else ''))

if __name__ == '__main__':
    main()

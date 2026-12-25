import os, sys
sys.setrecursionlimit(10000)

def solve(u, masks):
    full = (1 << u) - 1 if u else 0
    if not full:
        return []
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
    # greedy upper bound
    unc, best = full, []
    while unc:
        m, i = max(items, key=lambda x: (x[0] & unc).bit_count())
        if not (m & unc):
            break
        best.append(i)
        unc &= ~m
    def packing(unc):
        c = 0
        while unc:
            # element whose co-occurring set removes fewest uncovered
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
    def dfs(unc, chosen, limit):
        if not unc:
            return list(chosen)
        rem = limit - len(chosen)
        if rem <= 0 or failed.get(unc, -1) >= rem:
            return None
        if packing(unc) > rem:
            failed[unc] = max(failed.get(unc, -1), rem)
            return None
        maxgain = max((m & unc).bit_count() for m, _ in items)
        if (unc.bit_count() + maxgain - 1) // maxgain > rem:
            failed[unc] = max(failed.get(unc, -1), rem)
            return None
        # uncovered element with fewest covering sets
        be, bc = -1, None
        x = unc
        while x:
            b = x & -x
            e = b.bit_length() - 1
            if bc is None or len(cover[e]) < len(bc):
                be, bc = e, cover[e]
                if len(bc) <= 1:
                    break
            x ^= b
        for m, i in sorted(bc, key=lambda x: -(x[0] & unc).bit_count()):
            chosen.append(i)
            r = dfs(unc & ~m, chosen, limit)
            if r is not None:
                return r
            chosen.pop()
        failed[unc] = max(failed.get(unc, -1), rem)
        return None
    for limit in range(lb, len(best)):
        failed.clear()
        r = dfs(full, [], limit)
        if r is not None:
            return sorted(r)
    return sorted(best)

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
        ans = solve(u, masks)
        out.append(' '.join(map(str, [len(ans)] + ans)))
    os.makedirs('/output', exist_ok=True)
    with open('/output/answer.txt', 'w') as f:
        f.write('\n'.join(out) + ('\n' if out else ''))

if __name__ == '__main__':
    main()

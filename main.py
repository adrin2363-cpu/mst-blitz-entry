import sys


_PACK_SHIFT = 60
_ENDPOINT_MASK = (1 << 30) - 1
_WEIGHT_BIAS = 1 << 60


def solve(data):
    if not data:
        return -1
    values = list(map(int, data.split()))
    n, m = values[0], values[1]
    if n == 1:
        return 0

    us = values[2::3]
    vs = values[3::3]
    ws = values[4::3]
    packed = (m and min(ws) >= -_WEIGHT_BIAS and max(ws) < _WEIGHT_BIAS
              and n < (1 << 30))
    if packed:
        keys = [((w + _WEIGHT_BIAS) << _PACK_SHIFT) | (u << 30) | v
                for u, v, w in zip(us, vs, ws) if u != v]
        keys.sort()
    else:
        edges = sorted((w, u, v) for u, v, w in zip(us, vs, ws) if u != v)

    parent = list(range(n))
    size = [1] * n
    total = 0
    accepted = 0

    if packed:
        endpoint_mask = _ENDPOINT_MASK
        for key in keys:
            u = (key >> 30) & endpoint_mask
            v = key & endpoint_mask
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += (key >> _PACK_SHIFT) - _WEIGHT_BIAS
                accepted += 1
                if accepted == n - 1:
                    return total
    else:
        for w, u, v in edges:
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                accepted += 1
                if accepted == n - 1:
                    return total
    return total if accepted == n - 1 else -1


if __name__ == '__main__':
    raw = sys.stdin.buffer.read()
    sys.stdout.write(str(solve(raw)) + '\n')

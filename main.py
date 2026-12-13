import sys


def solve(data):
    toks = data.split()
    pos = 0
    t = int(toks[pos]); pos += 1
    out = []
    for _ in range(t):
        n = int(toks[pos]); m = int(toks[pos + 1]); pos += 2
        N2 = 2 * n
        g = [[] for _ in range(N2)]
        for _ in range(m):
            a = int(toks[pos]); b = int(toks[pos + 1]); pos += 2
            na = 2 * (a - 1) if a > 0 else 2 * (-a - 1) + 1
            nb = 2 * (b - 1) if b > 0 else 2 * (-b - 1) + 1
            g[na ^ 1].append(nb)
            g[nb ^ 1].append(na)

        comp = [-1] * N2
        indices = [-1] * N2
        low = [0] * N2
        on = bytearray(N2)
        scc = []
        idx = 0
        cid = 0
        for root in range(N2):
            if indices[root] != -1:
                continue
            indices[root] = low[root] = idx; idx += 1
            scc.append(root); on[root] = 1
            work = [root]
            it = [0]
            while work:
                v = work[-1]
                i = it[-1]
                gv = g[v]
                if i < len(gv):
                    it[-1] = i + 1
                    w = gv[i]
                    if indices[w] == -1:
                        indices[w] = low[w] = idx; idx += 1
                        scc.append(w); on[w] = 1
                        work.append(w); it.append(0)
                    elif on[w] and indices[w] < low[v]:
                        low[v] = indices[w]
                else:
                    work.pop(); it.pop()
                    if work and low[v] < low[work[-1]]:
                        low[work[-1]] = low[v]
                    if low[v] == indices[v]:
                        while True:
                            w = scc.pop(); on[w] = 0
                            comp[w] = cid
                            if w == v:
                                break
                        cid += 1
        ok = True
        for i in range(n):
            if comp[2 * i] == comp[2 * i + 1]:
                ok = False
                break
        out.append(b'SAT\n' if ok else b'UNSAT\n')
    return b''.join(out)


def main():
    with open(sys.argv[1], 'rb') as f:
        data = f.read()
    with open(sys.argv[2], 'wb') as f:
        f.write(solve(data))


if __name__ == '__main__':
    main()

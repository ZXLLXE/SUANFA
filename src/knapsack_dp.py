import sys

def read_input(path):
    with open(path, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]
    K, W, V = map(int, lines[0].split())
    n = int(lines[1])
    items = []
    for i in range(n):
        w, v, p, c = map(int, lines[2 + i].split())
        items.append((w, v, p, c))
    return K, W, V, items

def solve_single_3d(W, V, items):
    # 三维DP，并记录是否选取用于回溯
    n = len(items)
    dp = [[[0] * (V + 1) for _ in range(W + 1)] for _ in range(n + 1)]
    take = [[[False] * (V + 1) for _ in range(W + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        w, v, p, c = items[i - 1]
        for j in range(W + 1):
            for l in range(V + 1):
                dp[i][j][l] = dp[i - 1][j][l]
                if j >= w and l >= v:
                    val = dp[i - 1][j - w][l - v] + p
                    if val > dp[i][j][l]:
                        dp[i][j][l] = val
                        take[i][j][l] = True

    plan = []
    j, l = W, V
    for i in range(n, 0, -1):
        if take[i][j][l]:
            plan.append(i - 1)
            w, v, p, c = items[i - 1]
            j -= w
            l -= v
    plan.reverse()
    return dp[n][W][V], plan

def solve_single_rolling(W, V, items):
    # 二维滚动数组，空间 O(W*V)
    dp = [[0] * (V + 1) for _ in range(W + 1)]
    prev = [[None] * (V + 1) for _ in range(W + 1)]

    for idx, (w, v, p, c) in enumerate(items):
        for j in range(W, w - 1, -1):
            for l in range(V, v - 1, -1):
                cand = dp[j - w][l - v] + p
                if cand > dp[j][l]:
                    dp[j][l] = cand
                    prev[j][l] = (j - w, l - v, idx)

    plan = []
    j, l = W, V
    while prev[j][l] is not None:
        pj, pl, idx = prev[j][l]
        plan.append(idx)
        j, l = pj, pl
    plan.reverse()
    return dp[W][V], plan

def split_bounded(items):
    # 二进制拆分：(w,v,p,c) -> 若干 0-1 物品
    expanded = []
    for orig_idx, (w, v, p, c) in enumerate(items):
        k = 1
        remain = c
        while remain > 0:
            take_cnt = min(k, remain)
            expanded.append((w * take_cnt, v * take_cnt, p * take_cnt, take_cnt, orig_idx))
            remain -= take_cnt
            k <<= 1
    return expanded

def solve_single_bounded(W, V, items):
    expanded = split_bounded(items)
    dp = [[0] * (V + 1) for _ in range(W + 1)]
    prev = [[None] * (V + 1) for _ in range(W + 1)]

    for eidx, (w, v, p, cnt, orig_idx) in enumerate(expanded):
        for j in range(W, w - 1, -1):
            for l in range(V, v - 1, -1):
                cand = dp[j - w][l - v] + p
                if cand > dp[j][l]:
                    dp[j][l] = cand
                    prev[j][l] = (j - w, l - v, eidx)

    counts = [0] * len(items)
    j, l = W, V
    while prev[j][l] is not None:
        pj, pl, eidx = prev[j][l]
        _, _, _, cnt, orig_idx = expanded[eidx]
        counts[orig_idx] += cnt
        j, l = pj, pl
    return dp[W][V], counts

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'data/input_sample.txt'
    K, W, V, items = read_input(path)
    val, counts = solve_single_bounded(W, V, items)
    print('最大价值:', val)
    print('各物品选取数量:', counts)

if __name__ == '__main__':
    main()
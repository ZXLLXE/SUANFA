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

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'data/input_sample.txt'
    K, W, V, items = read_input(path)
    val, plan = solve_single_rolling(W, V, items)   # 这里由 3d 改为 rolling
    print('最大价值:', val)
    print('选取物品索引:', plan)

if __name__ == '__main__':
    main()
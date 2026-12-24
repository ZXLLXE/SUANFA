import sys


def read_input(path):
    with open(path, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]

    idx = 0
    K = int(lines[idx])
    idx += 1

    bags = []
    for _ in range(K):
        W, V = map(int, lines[idx].split())
        bags.append((W, V))
        idx += 1

    n = int(lines[idx])
    idx += 1

    items = []
    for _ in range(n):
        w, v, p, c = map(int, lines[idx].split())
        items.append((w, v, p, c))
        idx += 1

    return bags, items


def split_bounded(items):
    """二进制拆分：把 (w, v, p, c) 拆成若干 0-1 物品。"""
    expanded = []
    for orig_idx, (w, v, p, c) in enumerate(items):
        if c <= 0 or p <= 0:
            continue
        k = 1
        remain = c
        while remain > 0:
            take = min(k, remain)
            expanded.append((w * take, v * take, p * take, take, orig_idx))
            remain -= take
            k <<= 1
    return expanded


def _dp_table(expanded, W, V):
    """二维滚动数组 DP，返回 O(WV) 空间的最大价值表。"""
    dp = [[0] * (V + 1) for _ in range(W + 1)]

    for w, v, p, cnt, orig_idx in expanded:
        if w > W or v > V or p <= 0:
            continue
        for j in range(W, w - 1, -1):
            dj = dp[j]
            dpw = dp[j - w]
            for l in range(V, v - 1, -1):
                cand = dpw[l - v] + p
                if cand > dj[l]:
                    dj[l] = cand

    return dp


def _hirschberg(expanded, W, V, counts):
    """分治回溯，在 O(WV) 空间内得到各原始物品选取数量。"""
    if not expanded or W <= 0 or V <= 0:
        return

    if len(expanded) == 1:
        w, v, p, cnt, orig_idx = expanded[0]
        if w <= W and v <= V and p > 0:
            counts[orig_idx] += cnt
        return

    mid = len(expanded) // 2
    left_items = expanded[:mid]
    right_items = expanded[mid:]

    left_dp = _dp_table(left_items, W, V)
    right_dp = _dp_table(right_items, W, V)

    best_val = -1
    best_j = best_l = 0

    for j in range(W + 1):
        row_l = left_dp[j]
        row_r = right_dp[W - j]
        for l in range(V + 1):
            cand = row_l[l] + row_r[V - l]
            if cand > best_val:
                best_val = cand
                best_j, best_l = j, l

    _hirschberg(left_items, best_j, best_l, counts)
    _hirschberg(right_items, W - best_j, V - best_l, counts)


def solve_single_bounded(W, V, items, need_plan=True):
    """单背包：求最大价值；need_plan=True 时回溯各物品选取数量。"""
    expanded = split_bounded(items)
    dp = _dp_table(expanded, W, V)
    best_val = dp[W][V]

    counts = [0] * len(items)
    if need_plan and best_val > 0:
        _hirschberg(expanded, W, V, counts)

    return best_val, counts


def solve_multi(bags, items, need_plan=True):
    """
    多背包分配：
    - need_plan=True：逐背包分配，并从剩余数量中扣减；
    - need_plan=False：用于性能测试，只统计每个背包独立求解的计算量。
    """
    total_val = 0
    all_counts = []

    if not need_plan:
        for W, V in bags:
            val, counts = solve_single_bounded(W, V, items, need_plan=False)
            total_val += val
            all_counts.append(counts)
        return total_val, all_counts

    remaining = [[w, v, p, c] for (w, v, p, c) in items]

    for W, V in bags:
        cur_items = [tuple(x) for x in remaining]
        val, counts = solve_single_bounded(W, V, cur_items, need_plan=True)
        total_val += val
        all_counts.append(counts)

        for i in range(len(remaining)):
            remaining[i][3] = max(0, remaining[i][3] - counts[i])

    return total_val, all_counts


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'data/input_sample.txt'
    bags, items = read_input(path)

    total_val, all_counts = solve_multi(bags, items, need_plan=True)

    print('多背包总最大价值:', total_val)
    for k, counts in enumerate(all_counts, 1):
        print(f'背包{k}各物品分配数量:', counts)


if __name__ == '__main__':
    main()
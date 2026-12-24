import sys
import os
import time
import random
import tracemalloc

sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))
from knapsack_dp import solve_multi, read_input


def gen_items(n, seed=42, max_c=3):
    random.seed(seed)
    items = []
    for _ in range(n):
        w = random.randint(1, 30)
        v = random.randint(1, 30)
        p = random.randint(10, 100)
        c = random.randint(1, max_c)
        items.append((w, v, p, c))
    return items


def verify_sample():
    bags, items = read_input('data/input_sample.txt')
    total_val, all_counts = solve_multi(bags, items, need_plan=True)

    print('样例多背包总最大价值:', total_val)
    total_counts = [0] * len(items)

    for k, counts in enumerate(all_counts, 1):
        print(f'样例背包{k}分配数量:', counts)
        for i in range(len(items)):
            total_counts[i] += counts[i]

    for i, (_, _, _, c) in enumerate(items):
        assert total_counts[i] <= c, f'物品{i}数量超限: {total_counts[i]} > {c}'

    print('样例数量约束校验: 通过')


def run_case(name, n, bags, need_plan=False):
    items = gen_items(n, seed=n)

    t0 = time.perf_counter()
    val, _ = solve_multi(bags, items, need_plan=need_plan)
    dt = time.perf_counter() - t0

    tracemalloc.start()
    solve_multi(bags, items, need_plan=False)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print(
        f'{name}: N={n}, K={len(bags)}, '
        f'W={[b[0] for b in bags]}, V={[b[1] for b in bags]}, '
        f'value={val}, time={dt:.4f}s, '
        f'peak_mem={peak / 1024 / 1024:.2f}MB'
    )


if __name__ == '__main__':
    verify_sample()

    # 题目要求：物品数 50~200，背包载重 100~500
    run_case('T1', 50, [(100, 100)], need_plan=False)
    run_case('T2', 100, [(200, 150)], need_plan=False)
    run_case('T3', 200, [(500, 200)], need_plan=False)
    run_case('T4', 100, [(150, 150), (150, 150), (150, 150)], need_plan=False)
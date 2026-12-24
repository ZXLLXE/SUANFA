import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))
from knapsack_dp import solve_single_3d

def run_basic():
    W, V = 100, 100
    items = [(10, 10, 60, 1), (20, 20, 100, 1), (30, 30, 120, 1), (15, 15, 70, 1), (25, 25, 90, 1)]
    print('T1 基础测试最大价值:', solve_single_3d(W, V, items))

if __name__ == '__main__':
    run_basic()
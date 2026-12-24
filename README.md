# SUANFA

算法设计

\## 题目

多约束背包问题（重量、容积、数量限制 + 多组背包分配）。



\## 运行

py src/knapsack\_dp.py data/input\_sample.txt

py tests/test\_cases.py



\## 迭代记录

\- v0: 三维DP基础版

\- v1: 增加回溯输出分配方案

\- v2: 三维 DP 改二维滚动数组，空间降至 O(WV)

\- v3: 二进制拆分处理数量限制

\- v4: 多背包调度 + 分治回溯 + 多规模性能测试


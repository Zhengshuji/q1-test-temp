module

-- 归档用的**最小**根文件：只 import 与 (5b) 上界相关的四个模块。
-- 实际项目中的 MyProof/Theorems.lean 还 import 了许多其他文件；
-- 这里刻意只保留依赖链，便于单独阅读与编译。

public import MyProof.Theorems.Pencil
public import MyProof.Theorems.Factor
public import MyProof.Theorems.ABridge
public import MyProof.Theorems.UpperBound

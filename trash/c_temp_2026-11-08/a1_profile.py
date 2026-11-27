import io
p = 'proof/A.1/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 下界的**联合剖面**改进（专家第五轮 Q4）

原来写的是"两个下界相加"：
$$q_{\min}\ge\max\{r+\varepsilon,\ \rho+\max(c_0,1)\}.$$
专家的意见：这个式子把若干**独立取最小**的量相加，可能严格弱于真实的联合最小。正确的对象是**剖面**：

$$\mathfrak P:=\{(\rho(\mathcal L),c(\mathcal L)):\ \mathcal L\ \text{可容许}\},\qquad
\mathfrak P_{\rm spec}:=\{(\rho,c)\in\mathfrak P:\ (5b)\ \text{成立}\},$$
$$q_{\min}=\min_{(\rho,c)\in\mathfrak P}\ (\rho+c)\ \ge\ \min_{(\rho,c)\in\mathfrak P_{\rm spec}}(\rho+c).$$

**定义** $c_{\min}(\rho):=\min\{c:(\rho,c)\in\mathfrak P_{\rm spec}\}$（无则 $+\infty$）。则
$$\boxed{\ q_{\min}\ \ge\ \min_{\rho}\bigl\{\rho+c_{\min}(\rho)\bigr\}.}$$
由 F.1（秩屏障）可再加约束 $\rho\le r_*:=\min_\lambda r(\lambda)$，于是
$$q_{\min}\ \ge\ \min_{\rho\le r_*}\bigl\{\rho+c_{\min}(\rho)\bigr\}.$$

**为什么比加法界强**（专家给的例子）：若 $\mathfrak P=\{(2,5),(3,2),(4,1)\}$，则加法界给
$\rho_{\min}+c_{\min}=2+1=3$，而真实的 $\min(\rho+c)=\min\{7,5,5\}=5$。差距来自"$\rho$ 最小"与"$c$ 最小"
**不可同时达到**。

**现状与限定**：
* 这是**表述上的改进**，不是新的数值界——只有当 $c_{\min}(\rho)$ 被算出或给出上界时才有数值意义；
* $c_{\min}(\rho)$ 的闭式目前未知（B.28 的分层参数给了部分信息）；
* 本节不声称"加法界是错的"：加法界仍然成立，只是可能不紧。
'''
if '下界的**联合剖面**改进' not in s:
    s = s.rstrip('\n') + '\n\n' + SEC
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('A.1 卷宗已加联合剖面下界')

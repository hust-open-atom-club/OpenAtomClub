---
title: "Diffusion学习笔记（一）——DDPM、DDIM和加速采样"
layout: splash
excerpt: "2024-12-18"
date: 2024-12-18
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247485843&idx=1&sn=f4feb8ecc0d6a67589b7c90ffb90a8db&chksm=c0a0070a525e68687e6ae10a26781ca9c2759c6720471db1eef365aa5137de6e1eb75b23c9dd&scene=27#wechat_redirect"
mathjax: true
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

(本文转载自知乎上Hammour Yue的文章：[https://zhuanlan.zhihu.com/p/614147698](https://zhuanlan.zhihu.com/p/614147698) )

Diffusion是目前生成模型中研究的最大热点之一，所以想对此类模型进行更深入的学习。本文简单回顾一下DDPM，再介绍对其的一个改进DDIM。

## 1.DDPM简单回顾

[DDPM](https://arxiv.org/abs/2006.11239)就是通过对数据不断加噪成为真实噪声，和从真实噪声不断去噪还原成原始数据的过程中，学习到去噪的过程，进而就能对真实噪声进行随机采样，还原（生成）成各式各样的数据了。

更准确的说：设数据{::nomarkdown}$x_0${:/nomarkdown} 服从真实分布{::nomarkdown}$p(x_0)${:/nomarkdown}，定义加噪过程为{::nomarkdown}$x_t = \sqrt{\alpha_t} x_{t-1} + \sqrt{1-\alpha_t}\varepsilon_t${:/nomarkdown}，其中{::nomarkdown}$\varepsilon_t \sim N(0,1), t \in [1, T]${:/nomarkdown}，一般会选择合适的{::nomarkdown}$\alpha_t${:/nomarkdown}，使得{::nomarkdown}$\lim_{t\rightarrow T}\alpha_t = 0${:/nomarkdown}。如果用分布描述加噪过程，那么{::nomarkdown}$p(x_t \mid x_{t-1}) = N(\sqrt{\alpha_t} x_{t-1}, 1-\alpha_t)${:/nomarkdown}。并且容易发现{::nomarkdown}$p(x_t \mid x_0) = N(\sqrt{\bar{\alpha}_t} x_0, 1-\bar{\alpha}_t)${:/nomarkdown}，其中{::nomarkdown}$\bar{\alpha}_t = \prod_{i=1}^t \alpha_i${:/nomarkdown}，也就是说对于加噪过程，只需要一步就可以知道第{::nomarkdown}$t${:/nomarkdown} 步加噪后的{::nomarkdown}$x_t${:/nomarkdown} 的分布。

对于去噪过程{::nomarkdown}$p(x_{t-1} \mid x_t)${:/nomarkdown}，没办法直接得到，但可以利用贝叶斯公式知道：

$$
p(x_{t-1} \mid x_t, x_0) = N\left(\frac{\sqrt{\alpha_t}(1-\bar{\alpha}_{t-1})}{1-\bar{\alpha}_t} x_t + \frac{\sqrt{\bar{\alpha}_{t-1}}(1-\alpha_t)}{1-\bar{\alpha}_t} x_0, \frac{1-\bar{\alpha}_{t-1}}{1-\bar{\alpha}_t}(1-\alpha_t)\right) \quad (1.1)
$$

而通过{::nomarkdown}$p(x_t \mid x_0)${:/nomarkdown} 可知，{::nomarkdown}$x_0 = \mu(x_t, t) = \frac{1}{\sqrt{\bar{\alpha}_t}}(x_t - \sqrt{1-\bar{\alpha}_t}\varepsilon(x_t, t))${:/nomarkdown}，所以{::nomarkdown}$p(x_{t-1} \mid x_t)${:/nomarkdown} 为：

$$
\begin{align*}
p(x_{t-1} \mid x_t) &= p(x_{t-1} \mid x_t, \mu(x_t, t)) \\
&= N\left(\frac{\sqrt{\alpha_t}(1-\bar{\alpha}_{t-1})}{1-\bar{\alpha}_t}x_t + \frac{1-\alpha_t}{(1-\bar{\alpha}_t)\sqrt{\alpha_t}}(x_t - \sqrt{1-\bar{\alpha}_t}\varepsilon(x_t, t)), \frac{1-\bar{\alpha}_{t-1}}{1-\bar{\alpha}_t}(1-\alpha_t)\right) \\
&= N\left(\frac{1}{\sqrt{\alpha_t}}(x_t - \frac{1-\alpha_t}{\sqrt{1-\bar{\alpha}_t}}\varepsilon(x_t, t)), \frac{1-\bar{\alpha}_{t-1}}{1-\bar{\alpha}_t}(1-\alpha_t)\right)
\end{align*}
$$

这样我们就能从{::nomarkdown}$p(x_T \mid x_0) \sim p(x_T) = N(0,1)${:/nomarkdown} 中采样出{::nomarkdown}$x_T${:/nomarkdown}，然后一步步还原成{::nomarkdown}$x_0${:/nomarkdown} 了。

但问题是真实的{::nomarkdown}$\varepsilon(x_t, t)${:/nomarkdown} 不知道，所以只能训练一个神经网络{::nomarkdown}$\varepsilon_\theta(x_t, t)${:/nomarkdown} 逼近{::nomarkdown}$\varepsilon(x_t, t)${:/nomarkdown}，或者说训练{::nomarkdown}$p_\theta(x_{t-1} \mid x_t)${:/nomarkdown} 来逼近{::nomarkdown}$p(x_{t-1} \mid x_t)${:/nomarkdown}，根据{::nomarkdown}$p(x_{t-1} \mid x_t)${:/nomarkdown} 的形式，一般我们就定义：

$$
p_\theta(x_{t-1} \mid x_t) = N\left(\frac{1}{\sqrt{\alpha_t}}(x_t - \frac{1 - \alpha_t}{\sqrt{1 - \bar{\alpha}_t}} \varepsilon_\theta(x_t, t)), \sigma_t^2\right) \quad (1.3)
$$

其中{::nomarkdown}$\sigma_t^2${:/nomarkdown} 可以自由选择，实验发现，不论是方差是和{::nomarkdown}$p(x_{t-1} \mid x_t)${:/nomarkdown} 对齐，还是和{::nomarkdown}$p(x_t \mid x_{t-1})${:/nomarkdown} 对齐，生成质量差距不大。接着就能用训练好的{::nomarkdown}$p_\theta(x_{t-1} \mid x_t)${:/nomarkdown} 直接替换{::nomarkdown}$p(x_{t-1} \mid x_t)${:/nomarkdown}，就可以利用这个公式逐步采样生成了。那么损失函数就为：

$$
\mathcal{L} = KL(p(x_{t-1} \mid x_t) \parallel p_\theta(x_{t-1} \mid x_t)) = KL(p(x_{t-1} \mid x_t, \mu(x_t, t)) \parallel p_\theta(x_{t-1} \mid x_t)) \quad (1.4)
$$

$$
\propto \frac{(1 - \alpha_t)^2}{2\sigma_t \alpha_t (1 - \bar{\alpha}_t)} \|\varepsilon_\theta(x_t, t) - \varepsilon(x_t, t)\|^2
$$

KL散度实际上是{::nomarkdown}$(\mu - \mu_\theta)^2 / 2\sigma_t${:/nomarkdown}，在《概率视角下的生成模型》的式3.16有详细推导，这也是原论文损失函数的最终形式，完成了DDPM的推导。

## 2.[DDIM](https://arxiv.org/abs/2010.02502)

在DDPM的推导过程中，最终的损失函数并没有出现{::nomarkdown}$p(x_t \mid x_{t-1})${:/nomarkdown}，而{::nomarkdown}$p(x_t \mid x_{t-1})${:/nomarkdown} 更多只是为了导出边缘分布{::nomarkdown}$p(x_t \mid x_0)${:/nomarkdown}，因此实际上我们更加关心的是{::nomarkdown}$p(x_t \mid x_0)${:/nomarkdown}。所以一个合理的insight是，能不能跳过{::nomarkdown}$p(x_t \mid x_{t-1})${:/nomarkdown}，直接从{::nomarkdown}$p(x_t \mid x_0)${:/nomarkdown} 出发，然后得到损失函数和逆向过程{::nomarkdown}$p(x_{t-1} \mid x_t)${:/nomarkdown}。

那么直接先定义{::nomarkdown}$p(x_t \mid x_0) = N(\sqrt{\bar{\alpha}_t} x_0, 1 - \bar{\alpha}_t)${:/nomarkdown}，这里需要说明的是{::nomarkdown}$\bar{\alpha}_t${:/nomarkdown} 代表是独立的一个值（符号），并不是由{::nomarkdown}$\alpha_t${:/nomarkdown} 连乘得来的，因为此时的{::nomarkdown}$\alpha_t${:/nomarkdown} 没有定义，只是为了和DDPM的符号对应。同样，{::nomarkdown}$p(x_{t-1} \mid x_t)${:/nomarkdown} 没法直接算，所以考虑{::nomarkdown}$p(x_{t-1} \mid x_t, x_0)${:/nomarkdown}。根据之前的经验利用贝叶斯公式的话，需要知道{::nomarkdown}$p(x_t \mid x_{t-1})${:/nomarkdown}，但是显然也没法直接得出，但是可以利用边缘分布定义约束：

$$
p(x_{t-1} \mid x_t, x_0) = \int p(x_t \mid x_0) p(x_{t-1} \mid x_t, x_0) dx_t \quad (1.5)
$$

依然假定{::nomarkdown}$p(x_{t-1} \mid x_t, x_0)${:/nomarkdown} 为高斯分布，可以发现：

$$
p(x_{t-1} \mid x_t, x_0) = N\left(\sqrt{\bar{\alpha}_{t-1}} x_t + \sqrt{1 - \bar{\alpha}_{t-1} - \sigma^2_t} \frac{x_0 - \sqrt{\bar{\alpha}_t} x_t}{\sqrt{1 - \bar{\alpha}_t}}, \sigma^2_t\right) \quad (1.6)
$$

其中{::nomarkdown}$\sigma_t${:/nomarkdown} 是自由变量，容易验证式1.6满足式1.5。关于1.6式的推导原论文也没有给出合理的过程，而《生成扩散模型漫谈（四）：DDIM=高观点DDPM》这篇文章从待定系数法的角度推导出了式1.6。注意式1.6与式1.1的区别，容易理解，因为少了前向过程{::nomarkdown}$p(x_t \mid x_{t-1})${:/nomarkdown} 的约束，所以{::nomarkdown}$p(x_{t-1} \mid x_t, x_0)${:/nomarkdown} 的“自由度”变高了，而反映在具体公式上，{::nomarkdown}$p(x_t \mid x_{t-1})${:/nomarkdown} 实际上给{::nomarkdown}$p(x_{t-1} \mid x_t, x_0)${:/nomarkdown} 的方差带来了{::nomarkdown}$\frac{1 - \bar{\alpha}_{t-1}}{1 - \bar{\alpha}_t}(1 - \alpha_t)${:/nomarkdown} 的约束，这里的{::nomarkdown}$\alpha_t = \frac{\bar{\alpha}_t}{\bar{\alpha}_{t-1}}${:/nomarkdown}。换句话说，如果令{::nomarkdown}$\sigma^2_t = \frac{1 - \bar{\alpha}_{t-1}}{1 - \bar{\alpha}_t}(1 - \frac{\bar{\alpha}_t}{\bar{\alpha}_{t-1}})${:/nomarkdown}，那么就得到了经典的DDPM。但反过来，如果令式1.6的{::nomarkdown}$\sigma^2_t = \frac{1 - \bar{\alpha}_{t-1}}{1 - \bar{\alpha}_t}(1 - \frac{\bar{\alpha}_t}{\bar{\alpha}_{t-1}})${:/nomarkdown}，并不能得到前向过程

$$
p(x_t \mid x_{t-1}) = N\left(\sqrt{\frac{\bar{\alpha}_t}{\bar{\alpha}_{t-1}}} x_{t-1}, \sqrt{1-\frac{\bar{\alpha}_t}{\bar{\alpha}_{t-1}}}\right)
$$

的结论。若令{::nomarkdown}${\sigma_t^2}${:/nomarkdown} = 0 ，每一个{::nomarkdown}$x_{t-1}${:/nomarkdown} 被{::nomarkdown}$x_t${:/nomarkdown} 唯一确定，这样就是一个确定的隐变量模型，也是DDIM名字的由来。所以DDIM是包含了DDPM的结果，将Diffusion变得更加一般化。

得到{::nomarkdown}$p(x_{t-1} \mid x_t, x_0)${:/nomarkdown} 后，和DDPM的处理一样，可以得到{::nomarkdown}$p(x_{t-1} \mid x_t)${:/nomarkdown}：

$$
p(x_{t-1} \mid x_t) = p(x_{t-1} \mid x_t, \mu(x_t, t)) = N\left(\sqrt{\frac{\bar{\alpha}_{t-1}}{\bar{\alpha}_t}} x_t + \left(\sqrt{1 - \bar{\alpha}_{t-1} - \sigma^2_t} - \sqrt{\frac{\bar{\alpha}_{t-1}(1 - \bar{\alpha}_{t})}{\bar{\alpha}_t}}\right) \varepsilon(x_t, t), \sigma^2_t\right) \quad (1.7)
$$

再利用{::nomarkdown}$p(x_{t-1} \mid x_t)${:/nomarkdown} 的形式假设{::nomarkdown}$p_\theta(x_{t-1} \mid x_t)${:/nomarkdown}，进而损失函数为：

$$
\begin{align*}
\mathcal{L} &= KL\left(p(x_{t-1} \mid x_t) \parallel p_\theta(x_{t-1} \mid x_t)\right) \\
&= KL\left(p(x_{t-1} \mid x_t, \mu(x_t, t)) \parallel p_\theta(x_{t-1} \mid x_t)\right) \\
&\propto \frac{\left(\sqrt{1-\bar{\alpha}_{t-1}-\sigma_t^2}-\sqrt{\frac{\bar{\alpha}_{t-1}(1-\bar{\alpha}_t)}{\bar{\alpha}_t}}\right)^2}{2\sigma_t} \left\|\varepsilon_\theta(x_t, t)-\varepsilon(x_t, t)\right\|^2
\end{align*} \quad (1.8)
$$

式 1.8与式 1.4相比，仅仅损失系数有所不同。不过原作者认为实际上的损失函数是等价的，也就是说DDPM和DDIM的训练过程是一致的，那么可以使用原来DDPM训练好的模型，再利用“自由度”大的DDIM的采样公式进行生成，从而带来不同的生成结果。

但个人认为损失函数的系数对结果会存在一定影响，因为当进行批量训练时，不同批量之间的损失函数权重应当是不同的，不能简单的统一，所以理论上DDPM训练的模型不能被DDIM直接拿来用。但实验过程中发现这种影响基本可以忽略，甚至如果对每步{::nomarkdown}$t${:/nomarkdown}，忽略相关系数而仅仅优化{::nomarkdown}$\left\|\varepsilon_{\theta}(x_t, t)-\varepsilon(x_t, t)\right\|^2${:/nomarkdown}，也有可能会得到更好的结果。换种方式理解，若DDPM将模型优化得足够好，损失函数趋向于0，那么此时DDIM的损失函数同样也会趋向于0，所以使用DDPM训练好的模型而利用DDIM的公式进行采样也是很合理的。

## 3.加速采样

第一次接触到DDPM时，对于采样过程{::nomarkdown}$p(x_{t-1} \mid x_t)${:/nomarkdown} 产生了疑惑，为什么不能直接尝试求解{::nomarkdown}$p(x_{t-2} \mid x_t)${:/nomarkdown}，这样不是会更快得采样到{::nomarkdown}$x_0${:/nomarkdown}？如果考虑更一般的情况，设采样序列为{::nomarkdown}$\tau = \{\tau_n, \tau_{n-1}, \ldots, \tau_1, \tau_0\}${:/nomarkdown}，其中{::nomarkdown}$\tau_n = T, \tau_0 = 0, \tau \subseteq \{T, T-1, \ldots, 1, 0\}${:/nomarkdown}，那么根据式 1.7：

$$
p(x_{\tau_{n-1}} \mid x_{\tau_n}) = p(x_{\tau_{n-1}} \mid x_{\tau_n}, \mu(x_{\tau_n}, \tau_n))
$$

$$
= N\left(\sqrt{\frac{\bar{\alpha}_{\tau_{n-1}}}{\bar{\alpha}_{\tau_n}}} x_{\tau_n} + \left(\sqrt{\frac{\bar{\alpha}_{\tau_{n-1}}(1 - \bar{\alpha}_{\tau_n})}{\bar{\alpha}_{\tau_n}}} - \sqrt{1 - \bar{\alpha}_{\tau_{n-1}} - \sigma^2_{\tau_n}}\right) \varepsilon(x_{\tau_n}, \tau_n), \sigma^2_{\tau_n}\right) \quad (1.9)
$$

这样就得到了DDIM的加速采样公式，可以对任意指定序列进行采样生成了。且若{::nomarkdown}$\sigma^2_{\tau_n} = \frac{1 - \bar{\alpha}_{\tau_{n-1}}}{1 - \bar{\alpha}_{\tau_n}}(1 - \frac{\bar{\alpha}_{\tau_n}}{\bar{\alpha}_{\tau_n-1}})${:/nomarkdown}，即为DDPM的加速采样公式。

最后作者经过实验发现，减小采样步数加速生成，使图片更加平滑，但会损失多样性；而减小{::nomarkdown}$\sigma^2_{\tau_n}${:/nomarkdown} 能增加多样性；所以在减少采样步数的同时，应适当减小{::nomarkdown}$\sigma^2_{\tau_n}${:/nomarkdown} 的值，来保证图片生成质量。反过来想，如果在采样步数少的情况下还增大{::nomarkdown}$\sigma^2_{\tau_n}${:/nomarkdown}，增加了噪声的影响，那么生成的质量感觉也会不尽人意了。

## 4.总结

简单回顾了DDPM的建模、训练和生成的过程；跳过{::nomarkdown}$p(x_t \mid x_{t-1})${:/nomarkdown} 得到了更加一般化的DDIM模型；介绍了Diffusion中常用的加速采样的方式。

还有许多作者对Diffusion进行{::nomarkdown}$\alpha_t${:/nomarkdown} [策略](https://arxiv.org/abs/2102.09672)、采样策略、似然函数或可学习{::nomarkdown}$\sigma^2_t${:/nomarkdown} 等等上的改进，也取得了不错的效果。另外随着Diffusion模型的深入研究，与得分匹配、ODE和SDE等也建立起了联系，这也是今后学习和研究的主要方向。

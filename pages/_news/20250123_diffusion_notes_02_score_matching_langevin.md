---
title: "Diffusion学习笔记（二）—Score Matching、Langevin Equation和Diffusion的联系"
layout: splash
excerpt: "2025-01-23"
date: 2025-01-23
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247486315&idx=1&sn=56ffdf641f7c2b88a2088c389413e1c8&chksm=c00a6004c70eb1721d63c52bd773c58575c2dcc8ab032763f6d42d0798196a2624a1324bc819&scene=27#wechat_redirect"
mathjax: true
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

(本文转载自知乎上Hammour Yue的文章：[https://zhuanlan.zhihu.com/p/618685170](https://zhuanlan.zhihu.com/p/618685170) )

经过之前的讨论，对diffusion已经有了大致的认识，包括定义、训练过程、采样过程和相关的简单改进。为了更深入的学习，我们需要从不同的视角和更高维的观点来看待这个过程。在《[概率视角下的生成模型](https://zhuanlan.zhihu.com/p/611466195)》这篇文章中已经从隐变量角度出发，从概率的视角推导和建模了diffusion模型，提供了跟加噪去噪理解diffusion不一样的观点，未来还需要探讨从得分匹配（Score Matching）和随机微分方程（Stochastic Differential Equation）的角度理解diffusion模型。

这篇文章主要是沿着Yang Song大佬的这篇博客[Generative Modeling by Estimating Gradients of the Data Distribution](https://yang-song.net/blog/2021/score/)，将得分匹配算法、郎之万方程采样等方法逐渐与diffusion联系起来，感兴趣的读者非常建议直接阅读原文！

## 重申基于MCMC的EBM模型

{% raw %}
首先再回想一下我们的最终目的：合理的建模并估计出数据分布 {::nomarkdown}$p_\theta(x)${:/nomarkdown}，使其尽量逼近期望真实数据分布{::nomarkdown}$p(x)${:/nomarkdown}，这样就能从{::nomarkdown}$p_\theta(x)${:/nomarkdown}中采样，不断生成新的数据了。也可以不严格的说，只要能生成符合分布{::nomarkdown}$p(x)${:/nomarkdown}的数据，哪怕不知道{::nomarkdown}$p_\theta(x)${:/nomarkdown}的模型，那也相当于达到了我们的最终目的。在《概率视角下的生成模型》介绍过，EBM模型是假设{::nomarkdown}$p_\theta(x)=e^{{-q_\theta(x)}}/Z(\theta)${:/nomarkdown}，接着对{::nomarkdown}$\nabla_x\log p(x)${:/nomarkdown} 做出估计，估计的方法是优化Fisher散度：
{% endraw %}

{% raw %}
$$
\mathcal{L}=\int p(x)\Vert\nabla_x\log p(x)-s_\theta(x)\Vert^2dx=\mathbb{E}_{{x\sim p(x)}}\left[\Vert\nabla_x\log p(x)-s_\theta(x)\Vert^2\right]\quad (1)
$$
{% endraw %}

其中 {::nomarkdown}$s_\theta(x)=\nabla_x\log p_\theta(x)${:/nomarkdown}，称为得分（Score），并且可以利用一些方法[等价求解](https://www.jmlr.org/papers/volume6/hyvarinen05a/hyvarinen05a.pdf)。神奇的是，我们可以利用朗之万方程（Langevin Equation）从 {::nomarkdown}$\nabla_x\log p_\theta(x)${:/nomarkdown} 中采样得到 {::nomarkdown}$x\sim p_\theta(x)${:/nomarkdown}：

{% raw %}
$$
x_i=x_{{i-1}}+\epsilon\nabla_x\log p_\theta(x)+\sqrt{2\epsilon}\varepsilon_i;\quad i=1,2,\ldots,k\quad (2)
$$
{% endraw %}

{% raw %}
其中 {::nomarkdown}$\varepsilon_i\sim N(0,1)${:/nomarkdown}。当{::nomarkdown}$\epsilon\to0${:/nomarkdown}时，那么从任意分布采样得到的{::nomarkdown}$x_0${:/nomarkdown}，经过足够多次迭代后，也就是{::nomarkdown}$k\to\infty${:/nomarkdown}时，{::nomarkdown}$x_k\sim p_\theta(x)${:/nomarkdown}。这个方程也可以这样理解，在分布的空间中（例如图1）的任意位置先随机初始化{::nomarkdown}$x_0${:/nomarkdown}，每次迭代更新的新位置 ({::nomarkdown}$x_i${:/nomarkdown}) 是原来的位置 ({::nomarkdown}$x_{{i-1}}${:/nomarkdown}) 沿着梯度的方向走一小步 ({::nomarkdown}$\epsilon\nabla_x\log p_\theta(x)${:/nomarkdown})，接着再微微随机扰动一下 ({::nomarkdown}$\sqrt{2\epsilon}\varepsilon_i${:/nomarkdown})，反复迭代后，就会慢慢趋于稳定，逼近概率密度最大的值 ({::nomarkdown}$p_\theta(x)${:/nomarkdown})。
{% endraw %}

![二维混合高斯分布的概率密度热力图与表示得分的黑色向量场](/assets/images/20250123_diffusion_notes_02_score_matching_langevin/img-01.webp)

图1 二维混合高斯分布的概率密度和它的得分（向量场）

(图1 二维混合高斯分布的某数据概率密度和它的得分（向量场）)

{% raw %}
以上的结果说明了一件事，我们可以先利用得分配估计 {::nomarkdown}$\nabla_x\log p(x)${:/nomarkdown}，然后把{::nomarkdown}$\nabla_x\log p(x)${:/nomarkdown}带入郎之万方程进行迭代，得到的结果就服从{::nomarkdown}$p(x)${:/nomarkdown}，相当于从{::nomarkdown}$p(x)${:/nomarkdown}进行采样了。虽然没能求得{::nomarkdown}$p_{{\theta}}(x)${:/nomarkdown}的表达式或者对应的神经网络，但是也间接的通过{::nomarkdown}$\nabla_x\log p_{{\theta}}(x)${:/nomarkdown} 完成了我们采样数据的目标。
{% endraw %}

## Diffusion！利用噪声扰动改进

然而，方法总是不完美的。

真实的数据分布很可能是稀疏的，而不是平稳连续的，所以会出现某些区域特别集中的情况，某些区域稀疏的情况。例如图1，越红的部分代表数据越集中的地方，那么采样得到的概率就会越大，而大部分地方都比较稀疏。

回到公式1，在优化的时侯，如果{::nomarkdown}$x${:/nomarkdown}取值到了稀疏的地方，那么{::nomarkdown}$p(x)${:/nomarkdown}就会很小，这个时候对公式{::nomarkdown}$\Vert\nabla_x\log p(x)-s_\theta(x)\Vert^2${:/nomarkdown}的优化就会很差，因为一个很小的数乘以一个相对大的数还是很小，能够轻松的“欺骗”优化器，让优化器认为这一块已经训练得很好了。最后的结果是，数据稀疏的地方{::nomarkdown}$\nabla_x\log p_\theta(x)${:/nomarkdown}就会优化得很差，如果一开始数据{::nomarkdown}$x_0${:/nomarkdown}幸运的初始化到稠密的区域，这部分优化的比较好，能够顺利地通过公式2迭代到逼近{::nomarkdown}$p(x)${:/nomarkdown}的分布；可一旦采样到稀疏区域，就没办法生成逼近{::nomarkdown}$p(x)${:/nomarkdown}的数据了，例如图2：  

![数据得分与估计得分的对比图，绿色框内为准确区域，红色区域为不准确区域](/assets/images/20250123_diffusion_notes_02_score_matching_langevin/img-02.webp)

图2 绿色区域的得分基本一致，红色区域相差较大

(图2 绿色区域的得分基本一致，红色区域相差较大)

{% raw %}
如何解决这个问题呢？直观的看法就是想让绿色区域变大，那么我们可以添加一点噪声，使得分布更加平滑。具体的话就是令{::nomarkdown}$x_{{\sigma}}=x+\sigma\varepsilon${:/nomarkdown}，其中{::nomarkdown}$\varepsilon\sim N(0,1)${:/nomarkdown}，相当于给{::nomarkdown}$x${:/nomarkdown}添加了一个服从{::nomarkdown}$N(0,\sigma^2)${:/nomarkdown}分布的噪声，添加完噪声后的数据分布可能如图3所示：  
{% endraw %}

![添加噪声后的数据密度、扰动得分与估计得分三图对比，得分均落在准确区域](/assets/images/20250123_diffusion_notes_02_score_matching_langevin/img-03.webp)

图3 添加噪声后的数据分布、真实的得分和估计的得分

(图3 添加噪声后的数据分布、真实的得分和估计的得分)

显然绿色区域的部份就会被放大了，此时{::nomarkdown}$\nabla_x\log p(x_\sigma)${:/nomarkdown}能被训练得很好，最后采样能得到逼近{::nomarkdown}$p(x_\sigma)${:/nomarkdown}的数据了。那么如何得到{::nomarkdown}$x\sim p(x)${:/nomarkdown}呢？同理还是需要训练好{::nomarkdown}$\nabla_x\log p(x)${:/nomarkdown}，但是在采样初始化时，令{::nomarkdown}$x_\sigma${:/nomarkdown}为初始值，而不是随机采样，接着用期之方程迭代，就能得到逼近{::nomarkdown}$p(x)${:/nomarkdown}的数据了。

所以实际上我们解决问题的思路是：想办法将{::nomarkdown}$x_0${:/nomarkdown}尽量初始化到{::nomarkdown}$\nabla_x\log p(x)${:/nomarkdown}的绿色区域上。为了得到这样良好的{::nomarkdown}$x_0${:/nomarkdown}，就要对原始数据添加扰动噪声，扩大Accurate的区域，训练加噪后的新得分。这样随机采样后，通过新得分对应的期之方程迭代，最后得到的{::nomarkdown}$x_0${:/nomarkdown}就很有可能能落在{::nomarkdown}$\nabla_x\log p(x)${:/nomarkdown}的绿色区域上了，最后就可以利用{::nomarkdown}$\nabla_x\log p(x)${:/nomarkdown}对应的期之方程迭代得到{::nomarkdown}$x${:/nomarkdown}了。

整理一下，为了解决{::nomarkdown}$\nabla_x\log p(x)${:/nomarkdown}训练后存在一部分Inaccurate的区域导致采样结果差的问题，步骤为：

1. 1\. 对原始数据添加噪声得到{::nomarkdown}$x_\sigma=x+\sigma\varepsilon${:/nomarkdown}；
2. 2\. 同时训练得到{::nomarkdown}$\nabla_x\log p(x)${:/nomarkdown}和{::nomarkdown}$\nabla_x\log p(x_\sigma)${:/nomarkdown}；
3. 3\. 随机初始化{::nomarkdown}$x_0${:/nomarkdown}，带入由{::nomarkdown}$\nabla_x\log p(x_\sigma)${:/nomarkdown}得到的朗之万方程进行迭代，最终得到的{::nomarkdown}$x_0${:/nomarkdown}。
4. 4\. 将 {::nomarkdown}$x_\sigma${:/nomarkdown} 带入由 {::nomarkdown}$\nabla_x\log p(x)${:/nomarkdown} 得到的朗之万方程进行迭代，最终得到 {::nomarkdown}$x${:/nomarkdown} 。

{% raw %}
需要注意的是，对于过程2，我们可以利用一个神经网络同时训练这两个得分，类似于diffusion的{::nomarkdown}$p_{{\theta}}(x_{{t-1}}\mid x_t)${:/nomarkdown}训练时将 {::nomarkdown}$t${:/nomarkdown} 作为参数输入的思想，这里只需要将 {::nomarkdown}$\sigma${:/nomarkdown} 作为参数控制和 {::nomarkdown}$x${:/nomarkdown} 合并输入即可。
{% endraw %}

{% raw %}
然而，上述情况是比较理想的，一般不太可能添加一次扰动噪声就能把绿色区域扩大到整个区域。所以可以多步的添加噪声，例如可以令{::nomarkdown}$x_{{\sigma_1}}=x+\sigma_1\varepsilon_1${:/nomarkdown}，{::nomarkdown}$x_{{\sigma_2}}=x_{{\sigma_1}}+\sqrt{\sigma_2^2-\sigma_1^2}\varepsilon_2${:/nomarkdown}和{::nomarkdown}$x_{{\sigma_3}}=x_{{\sigma_2}}+\sqrt{\sigma_3^2-\sigma_2^2}\varepsilon_3${:/nomarkdown}（事实上原博客用的是{::nomarkdown}$x_{{\sigma_1}}=x+\sigma_1\varepsilon_1${:/nomarkdown}，{::nomarkdown}$x_{{\sigma_2}}=x+\sigma_2\varepsilon_2${:/nomarkdown}和{::nomarkdown}$x_{{\sigma_3}}=x+\sigma_3\varepsilon_3${:/nomarkdown}，且令{::nomarkdown}$\sigma_1&lt;\sigma_2&lt;\sigma_3${:/nomarkdown}，但只是换种方式改写，这里是为了与Diffusion中加噪过程对应上，方便产生联系）。接着用后一步迭代的最终结果作为前一步的初始化值：  
{% endraw %}

![按噪声强度σ1<σ2<σ3递增排列的三组数据密度与采样点分布图](/assets/images/20250123_diffusion_notes_02_score_matching_langevin/img-04.webp)

alt text

(图4 多步添加噪声的数据分布和采样点分布)

到此，Diffusion的轮廓逐渐显现出来。多步添加扰动噪声的过程类似Diffusion中前向传播的过程；最终都得到了一个逼近标准高斯分布的结果，这样的分布会更加平滑，因此Accurate的区域会基本覆盖整个空间，就能在整个空间上随机初始化值，也正对应了Diffusion中从先验 {::nomarkdown}$p(z)${:/nomarkdown} 中采样的过程；利用上一步得到的初始化值，不断利用朗之万方程逐步迭代，最终得到{::nomarkdown}$x${:/nomarkdown}，也正对应了Diffusion中一步一步反向的生成过程。

但明显看到，在采样生成时，向前每一步都需要非常多次的朗之万方程迭代，所以整个过程的花费其实是相当大的。相比之下Diffusion就显得简便多了，就像是利用一个神经网络拟合了所有不同朗之万方程多步的迭代过程，所以不得不说神经网络的拟合能力是真的强...

值得一提的是，对于训练过程：

{% raw %}
$$
\mathcal{L}_{{\sigma_i}}=\mathbb{E}_{{p(x_{{\sigma_i}})}}\left[\Vert\nabla_{{x_{{\sigma_i}}}}\log p(x_{{\sigma_i}})-s_\theta(x_{{\sigma_i}})\Vert^2\right]\quad (3)
$$
{% endraw %}

由于是由加噪声得来的，因此根据[论文](https://www.iro.umontreal.ca/~vincentp/Publications/smdae_techreport.pdf)，可以将损失函数写成：

{% raw %}
$$
\mathcal{L}_{{\sigma_i}}=E_{{p(x_{{\sigma_i}},x)}}[{\vert}{\vert}\nabla_{{x_{{\sigma_i}}}}\log p(x_{{\sigma_i}}{\vert}x)-s_{{\theta}}(x_{{\sigma_i}}){\vert}{\vert}^2]\quad (4)
$$
{% endraw %}

{% raw %}
其中 {::nomarkdown}$p(x_{{\sigma_i}}{\vert}x)${:/nomarkdown} 服从正态分布，因此：
{% endraw %}

{% raw %}
$$
\nabla_{{x_{{\sigma_i}}}}\log p(x_{{\sigma_i}}{\vert}x)=-\frac{x_{{\sigma_i}}-x}{\sigma_i^2}=-\frac{\epsilon_i}{\sigma_i}\quad (5)
$$
{% endraw %}

与 (4) 相比，减少了一次求导运算。

因此，基于得分匹配和朗之万方程的EBM模型和Diffusion的模型联系十分紧密，从另一个视角揭示了Diffusion模型的本质，方便我们更加深入理解和优化Diffusion模型。

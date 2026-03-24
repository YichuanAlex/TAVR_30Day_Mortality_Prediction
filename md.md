第二部分步骤 12：临床决策曲线分析 (DCA)

统计学设计 (Statistical Design)

纳入变量：数据集：验证集 (Validation Set)。核心变量 (Variables Needed)：

i. 结局 (Outcome)：30天死亡 (0 或 1)。

ii. 新模型预测概率 (New Model Probability)：基于逻辑回归方程计算出的P值 (0~1)。

iii. STS 评分 (STS Probability)：作为 Reference。

注意：如果原始 STS 是百分数（如 5.2%），计算时需除以 100 转化为小数 (0.052)。计算逻辑：

- 设定一系列**阈值概率** ($P_t$)（例如从 0 到 0.8，步长 0.01）。

- 在每个阈值下，假设：如果 $P_{pred} > P_t$，则判定为"高危/阳性"并采取干预。

- 计算**净获益** (Net Benefit, NB)：

$$NB = \frac{TruePositives}{N} - \frac{FalsePositives}{N} \times \frac{P_t}{1-P_t}$$

- 输出图表标题**：Decision Curve Analysis (Validation Set)

- **X 轴**：Threshold Probability (阈值概率)

- 范围：0.0 ~ 0.8（覆盖绝大多数临床决策区间）。

- **Y 轴**：Net Benefit (净获益)

- 含义：每 100 个患者中能净增加的"获益人数"。

- **包含的曲线 (4条)**：

1. **New Model** (红色实线，加粗)：您的模型。

2. **STS Score** (蓝色虚线)：唯一的对手。

3. **Treat All** (灰色细线)：假设所有人都干预。

4. **Treat None** (黑色横线，Y=0)：假设都不干预。

**3. 预期结果 (Expected Results)**

- **红色在蓝色之上**：在主要的临床决策区间（通常是 risk threshold = 5% ~ 40% 这个范围），New Model 的曲线应明显高于 STS Score 的曲线。 `/Users/jiangzixi/Downloads/TAVR/output_2/fig8_DCA_validation.png`  请你确保新生成的图片中包含图例的四条曲线、支持预期结果并符合类似研究的一般特征










第三部分，步骤5C：1年结局的临床决策曲线分析（DCA）
纳入变量 (Variables Included)
人群 (Population)：全队列 (Total Cohort, n=1682)。
预测变量 (Predictor)：基于 30 天结局构建的模型预测概率 (Predicted Probability of 30-day Mortality)不重新建模，使用第二部分的建模。
结局变量 (Outcome)：1 年全因死亡 (1-Year All-cause Mortality)。
定义：二分类变量（0=存活，1=死亡）。
统计方法 (Statistical Methods)

**方法名称：** 决策曲线分析 (Decision Curve Analysis, DCA)。

**核心计算：**
- 计算在不同 **阈值概率** (Threshold Probability, $p_t$) 下的 **净获益** (Net Benefit)。
- 公式：$Net Benefit = \frac{True Positives}{N} - \frac{False Positives}{N} \times \frac{p_t}{1-p_t}$

**参考线对比：**
- **Model 线：** 您的预测模型。
- **All 线 (Treat All)：** 假设所有患者都被认为是高危并接受干预（这在 1 年死亡率较高时是一个强有力的竞争对手）。
- **None 线 (Treat None)：** 假设不干预任何患者（净获益为 0）。
产出： 图片：1 年结局决策曲线图 (Figure) 和表格1个  净获益数据表 (Table)
图片示例：
**X 轴：** Threshold Probability (%)。建议范围 0% - 60%。
- **理由：** TAVR 患者 1 年死亡率通常在 10%-15% 左右，很少有医生会设定超过 50% 的风险阈值才去干预，所以 0-60% 是最具临床意义的区间。

**Y 轴：** Net Benefit。

**图例 (Legend)：**
- 🔴 **Model** (您的模型，通常用红色或粗线)
- 🔵 **All** (全干预，参考线)
- ⚫ **None** (不干预，水平线)     表格示例：包含列：
Threshold Probability (阈值：0.05, 0.10, 0.15 ... 0.50)
Net Benefit (Model) 
Net Benefit (All)
Net Benefit (None)
预期结果：1.Model 曲线（红线）应当在 较宽的阈值范围（例如 5% ~ 50%）内，位于 All
**标题**  
- 第一部分·步骤1：构建 TVT‑like 基线风险模型

**步骤要求**  
- 研究对象：2014–2024 年接受 TAVR 的所有患者  
- 模型类型：多变量 Logistic 回归  
- 因变量：30 天全因死亡（0/1）  
- 自变量（强制纳入，不筛选）：年龄（连续）、eGFR（连续）、透析（是/否）、NYHA IV（是/否）、严重 COPD（是/否）、非股动脉入路（是/否）、术前危重状态（是/否）  
- 所有变量同时进入模型；不做 stepwise、不按 P 值剔除

**输出文件**  
- 多因素Logistic回归结果（XLSX）: [table1_TVT_like_multivariable_logistic.xlsx](file:///Users/jiangzixi/Downloads/TAVR/output_1/table1_TVT_like_multivariable_logistic.xlsx)

**使用方法**  
- 打开结果表，查看每个强制变量的OR、95%CI与P值；该表用于描述模型结构与效应方向，不执行基于P值的剔除。

**结果描述（学术写作）**  
- TVT‑like模型以临床关键变量为核心，采用多变量Logistic回归估计30天死亡风险。各变量均同时进入模型，避免因逐步法造成的选择偏倚。  
- 预期效应方向：年龄OR>1.05且显著；eGFR的OR位于0.85–0.95区间；非股动脉入路及术前危重状态的OR＞1且统计学显著，整体方向符合临床生理逻辑。

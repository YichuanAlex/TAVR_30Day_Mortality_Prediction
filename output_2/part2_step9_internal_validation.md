**标题**  
- 第二部分·步骤9：内部验证（Bootstrap）与列线图

**步骤要求**  
- 方法：Bootstrap重抽样（1000次）  
- 指标：校正后AUC、校准斜率、Optimism  
- 预期结果：校正后AUC下降<0.03、校准斜率接近1  
- 产出：表5＋图5（内部验证指标）、构建1张列线图（Nomogram），图注可给C‑index

**输出文件**  
- 内部验证指标（JSON）: [table5_internal_validation_metrics_dev.json](file:///Users/jiangzixi/Downloads/TAVR/output_2/table5_internal_validation_metrics_dev.json)  
- 列线图（Nomogram）: [fig6_nomogram.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig6_nomogram.png)

**使用方法**  
- 阅读JSON中的AUC校正与校准斜率；结合列线图以临床变量为刻度估计个体风险，并在图注报告C‑index。

**结果描述（学术写作）**  
- Bootstrap结果显示模型乐观偏倚有限，校准斜率接近1；列线图实现临床变量到个体风险的直观映射，便于床旁决策与沟通。***

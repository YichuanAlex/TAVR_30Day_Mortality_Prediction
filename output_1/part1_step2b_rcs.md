**标题**  
- 第一部分·步骤2（模型假设验证）：连续变量的 logit–linear 假设检查（RCS）

**步骤要求**  
- 检查对象：年龄、eGFR  
- 方法：限制性立方样条（Restricted Cubic Spline, RCS），结点数3–4  
- 检验：线性模型 vs 含 spline 项模型，使用 Wald 或似然比检验  
- 决策：P>0.05 接受线性；P≤0.05 存在非线性，保留spline或合理分组  
- 预期结果：年龄线性或近线性；eGFR允许轻度非线性  
- 产出：图S1（年龄RCS）与图S2（eGFR RCS）

**输出文件**  
- 图S1 年龄RCS: [figS1_RCS_Age.png](file:///Users/jiangzixi/Downloads/TAVR/output_1/figS1_RCS_Age.png)  
- 图S2 eGFR RCS: [figS2_RCS_eGFR.png](file:///Users/jiangzixi/Downloads/TAVR/output_1/figS2_RCS_eGFR.png)

**使用方法**  
- 阅读RCS曲线与置信区间判断线性假设；若显著非线性，可在建模中使用spline项或进行合理分层。

**结果描述（学术写作）**  
- 年龄与30天死亡风险呈近线性关系，支持其以连续形式进入模型；eGFR显示轻度非线性趋势，但总体方向稳定，提示肾功能下降与风险升高的关联。

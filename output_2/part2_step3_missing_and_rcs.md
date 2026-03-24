**标题**  
- 第二部分·步骤3：缺失值处理与连续变量形式检查（RCS）

**步骤要求**  
- 缺失值处理：<5% 完全案例；5–20% 采用MICE（连续变量PMM，分类变量logistic/多分类），先生成缺失模式表  
- 连续变量logit–linear假设：RCS（3–4 knots）；若不线性，优先保留连续＋RCS，其次对数转换，临床阈值二分仅作为最后手段  
- 产出：关键连续变量与30天死亡风险的RCS图（年龄、BMI、EF、左室舒张末径、EGFR、白蛋白、CRP、NT‑proBNP、左/右冠脉开口高度）

**输出文件**  
- 缺失模式（XLSX）: [table_missing_pattern.xlsx](file:///Users/jiangzixi/Downloads/TAVR/output_2/table_missing_pattern.xlsx)  
- 非线性检验（XLSX）: [table_rcs_nonlinearity.xlsx](file:///Users/jiangzixi/Downloads/TAVR/output_2/table_rcs_nonlinearity.xlsx)  
- RCS图（示例10幅）: [fig1_RCS_S1_age.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig1_RCS_S1_age.png), [fig1_RCS_S2_BMI.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig1_RCS_S2_BMI.png), [fig1_RCS_S3_ef.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig1_RCS_S3_ef.png), [fig1_RCS_S4_lvidd.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig1_RCS_S4_lvidd.png), [fig1_RCS_S5_egfr.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig1_RCS_S5_egfr.png), [fig1_RCS_S6_albumin.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig1_RCS_S6_albumin.png), [fig1_RCS_S7_crp.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig1_RCS_S7_crp.png), [fig1_RCS_S8_ntprobnp.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig1_RCS_S8_ntprobnp.png), [fig1_RCS_S9_lca_height.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig1_RCS_S9_lca_height.png), [fig1_RCS_S10_rca_height.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig1_RCS_S10_rca_height.png)

**使用方法**  
- 先检查缺失模式与比例，基于规则执行插补；随后阅读RCS图与非线性检验结果，确定连续变量在后续模型中的最终形式。

**结果描述（学术写作）**  
- 多重插补控制了信息损失；多数连续变量满足近线性假设，少数变量存在轻度非线性并通过RCS妥善刻画，保证模型的函数形式与临床解释性。***

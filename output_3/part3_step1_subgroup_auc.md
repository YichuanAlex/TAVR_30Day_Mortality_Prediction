**标题**  
- 第三部分·步骤1：各亚组的判别力评估（ROC/AUC）

**步骤要求**  
- 亚组变量：年龄（≥80 vs <80）、性别（男 vs 女）、瓣膜类型（BAV vs TAV）、肾功能（CKD vs 非CKD）、LVEF（<40% vs ≥40%）、手术入路（经股 vs 非经股）  
- 样本：全体患者1684例；每次仅按一个维度分层  
- 计算：ROC曲线、AUC、95%CI（bootstrap）  
- 预期结果：总体AUC与第二部分一致或略高；各亚组AUC大多≥0.70且CI重叠（稳定）  
- 产出：表1（各亚组AUC），图1（森林图），图2（各亚组ROC曲线）

**输出文件**  
- 表1 亚组AUC（XLSX）: [table1_subgroup_AUC.xlsx](file:///Users/jiangzixi/Downloads/TAVR/output_3/table1_subgroup_AUC.xlsx)  
- 森林图（AUC）: [fig1_forest_AUC.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig1_forest_AUC.png)  
- ROC（示例若干）: [fig2_ROC_Age_ge_80.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2_ROC_Age_ge_80.png), [fig2_ROC_Age_lt_80.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2_ROC_Age_lt_80.png), [fig2_ROC_Male.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2_ROC_Male.png), [fig2_ROC_Female.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2_ROC_Female.png), [fig2_ROC_BAV.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2_ROC_BAV.png), [fig2_ROC_TAV.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2_ROC_TAV.png), [fig2_ROC_CKD.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2_ROC_CKD.png), [fig2_ROC_Non_CKD.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2_ROC_Non_CKD.png), [fig2_ROC_Femoral_Access.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2_ROC_Femoral_Access.png), [fig2_ROC_Non_femoral_Access.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2_ROC_Non_femoral_Access.png), [fig2_ROC_LVEF_lt_40pct.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2_ROC_LVEF_lt_40pct.png), [fig2_ROC_LVEF_ge_40pct.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2_ROC_LVEF_ge_40pct.png)

**使用方法**  
- 阅读表1中各亚组AUC与95%CI；通过森林图直观比较各亚组的判别力；分别查看各亚组ROC曲线形态与稳定性。

**结果描述（学术写作）**  
- 总体与亚组的AUC呈现稳定一致的趋势，多数亚组AUC≥0.70且置信区间重叠，表明模型在不同临床情境下具有稳健的判别能力。***

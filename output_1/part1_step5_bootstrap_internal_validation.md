**标题**  
- 第一部分·步骤5：Bootstrap 内部验证（判别力校正）

**步骤要求**  
- 抽样设置：有放回，1000次，样本量等于原始样本量  
- 每次循环：在bootstrap样本中拟合TVT‑like模型，计算AUC_boot；将模型应用于原始样本，计算AUC_test  
- 计算1000次的平均optimism，得到校正后AUC  
- 预期结果：校正后AUC较表观值下降≤0.02（理想）或≤0.05（可接受），且校正后AUC≥0.65  
- 产出：表3　判别能力评估（表观与校正后AUC）

**输出文件**  
- AUC校正评估（XLSX）: [table3_auc_bootstrap.xlsx](file:///Users/jiangzixi/Downloads/TAVR/output_1/table3_auc_bootstrap.xlsx)

**使用方法**  
- 阅读表中表观AUC、平均optimism与校正后AUC的对比，评估模型的稳健性与过拟合风险。

**结果描述（学术写作）**  
- Bootstrap内验证显示模型的过拟合程度较低，校正后AUC与表观AUC差异有限，仍维持在可接受的判别力范围，支持其在相似队列中的可推广性。

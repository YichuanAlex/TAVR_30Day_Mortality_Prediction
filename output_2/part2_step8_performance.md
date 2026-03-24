**标题**  
- 第二部分·步骤8：模型预测性能评估（判别＋校准）

**步骤要求**  
- 判别：ROC曲线、AUC（95% CI）  
- 校准：校准曲线、Hosmer–Lemeshow检验描述  
- 预期结果：AUC ≥ 0.75、校准曲线接近45°  
- 产出：图4＋表述（开发/验证集ROC与AUC）、图5（开发/验证集校准曲线；图中增加AUC与95%CI）

**输出文件**  
- ROC（开发集）: [fig4_ROC_final_model_dev.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig4_ROC_final_model_dev.png)  
- ROC（验证集）: [fig4_ROC_final_model_val.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig4_ROC_final_model_val.png)  
- ROC叠加（验证集，最终模型 vs TVT-like+5历史模型）: [fig7_ROC_models_compare_val.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig7_ROC_models_compare_val.png)  
- 校准（开发集）: [fig5_calibration_final_model_dev.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig5_calibration_final_model_dev.png)  
- 校准（验证集）: [fig5_calibration_final_model_val.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig5_calibration_final_model_val.png)  
- 验证集AUC比较（XLSX）: [table4b_model_auc_compare_val.xlsx](file:///Users/jiangzixi/Downloads/TAVR/output_2/table4b_model_auc_compare_val.xlsx)
 - 性能汇总（开发/验证）（XLSX）: [table6_model_performance_summary.xlsx](file:///Users/jiangzixi/Downloads/TAVR/output_2/table6_model_performance_summary.xlsx)
- 模型效能比较（DeLong/IDI/cNRI）（XLSX）: [table7_model_compare_val_idi_nri.xlsx](file:///Users/jiangzixi/Downloads/TAVR/output_2/table7_model_compare_val_idi_nri.xlsx)

**使用方法**  
- 比较开发/验证集的AUC与曲线形态，评估泛化能力；结合校准图与Hosmer–Lemeshow检验的统计量与P值、Brier score、校准斜率/截距，对风险估计的一致性做出判断；相关数值亦见性能汇总表。

**结果描述（学术写作）**  
- 最终模型在开发与独立验证集均表现出较高的判别力（AUC≥0.75）与良好校准；两集之间的一致性支持模型的外部稳健性。***

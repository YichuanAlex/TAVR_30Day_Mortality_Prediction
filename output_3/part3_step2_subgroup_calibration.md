**标题**  
- 第三部分·步骤2：亚组内校准分析

**步骤要求**  
- 在每个亚组内按预测风险分位数（如五分位）计算平均预测概率与实际观察死亡率，绘制校准曲线；  
- 预期结果：校准线接近45°，高风险端略有偏差可接受  
- 产出：主要亚组的校准曲线（6个亚组全部绘制）

**输出文件（示例）**  
- 年龄≥80: [fig2b_calibration_Age_ge_80.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2b_calibration_Age_ge_80.png)  
- 年龄<80: [fig2b_calibration_Age_lt_80.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2b_calibration_Age_lt_80.png)  
- 男性/女性: [fig2b_calibration_Male.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2b_calibration_Male.png), [fig2b_calibration_Female.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2b_calibration_Female.png)  
- BAV/TAV: [fig2b_calibration_BAV.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2b_calibration_BAV.png), [fig2b_calibration_TAV.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2b_calibration_TAV.png)  
- CKD/非CKD: [fig2b_calibration_CKD.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2b_calibration_CKD.png), [fig2b_calibration_Non_CKD.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2b_calibration_Non_CKD.png)  
- 入路（经股/非经股）: [fig2b_calibration_Femoral_Access.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2b_calibration_Femoral_Access.png), [fig2b_calibration_Non_femoral_Access.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2b_calibration_Non_femoral_Access.png)  
- LVEF（<40%/≥40%）: [fig2b_calibration_LVEF_lt_40pct.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2b_calibration_LVEF_lt_40pct.png), [fig2b_calibration_LVEF_ge_40pct.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig2b_calibration_LVEF_ge_40pct.png)

**使用方法**  
- 在各亚组图中比较分位组的预测概率与观察死亡率；结合45°参考线进行一致性评估。

**结果描述（学术写作）**  
- 多数亚组的校准曲线与理想线高度接近，高风险端的轻度偏离在统计与临床上均可接受，提示模型在不同人群分层下的校准稳定性。***

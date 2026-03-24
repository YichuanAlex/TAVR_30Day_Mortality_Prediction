**标题**  
- 第一部分·步骤6：TVT‑like 模型的校准评估

**步骤要求**  
- 方法：按预测概率五分位分组（quintiles），绘制校准曲线：横轴为预测概率，纵轴为观察死亡率，参考线为45°  
- 辅助：Hosmer–Lemeshow检验（与分组策略一致），仅作为辅助指标  
- 预期结果：整体接近45°线；低风险区校准良好；高风险端轻度偏离可接受  
- 产出：图2 校准曲线（按预测风险五分位分组）

**输出文件**  
- 图2 校准曲线: [fig2_calibration_TVT_like.png](file:///Users/jiangzixi/Downloads/TAVR/output_1/fig2_calibration_TVT_like.png)  
- 校准度量指标（JSON）: [calibration_metrics.json](file:///Users/jiangzixi/Downloads/TAVR/output_1/calibration_metrics.json)

**使用方法**  
- 阅读各分位组的平均预测概率与观察死亡率的对应关系，并结合Hosmer–Lemeshow结果进行辅助判断。

**结果描述（学术写作）**  
- 校准分析显示模型在低风险范围内拟合良好，整体趋势接近理想参考线；高风险端出现轻度偏离但仍在可接受范围，提示模型在不同风险段具有稳定的预测一致性。

**标题**  
- 第三部分·步骤4：1 年死亡结局的判别力评估（总体）

**步骤要求**  
- 统计学方法：Harrell’s C-index＋1年时间点的time‑dependent AUC  
- 呈现方式：①总体C‑index（95%CI）②按预测风险（如tertile）进行风险分层 ③绘制总体KM曲线  
- 预期结果：C‑index ≥0.70为很好，0.65–0.70可接受；KM曲线分层明显，Log‑rank P < 0.05

**输出文件**  
- 1年性能指标（XLSX）: [table3_1y_performance.xlsx](file:///Users/jiangzixi/Downloads/TAVR/output_3/table3_1y_performance.xlsx)  
- 总体KM曲线（按风险tertile分层）: [fig3_KM_1y_overall.png](file:///Users/jiangzixi/Downloads/TAVR/output_3/fig3_KM_1y_overall.png)

**使用方法**  
- 在表格中读取总体C‑index与time‑dependent AUC（含95%CI）；并结合总体KM曲线评估风险分层的可见分离度与统计显著性。

**结果描述（学术写作）**  
- 模型在1年死亡结局上的总体判别力达到预期水平。风险分层规则：按Step2模型的30天死亡预测概率的全局分位数进行tertile分层（P33/P67），本次切点为P33=0.000011、P67=0.000270。整体三组之间进行Log‑rank检验，并报告两两比较（Bonferroni校正）；表格已包含C‑index与AUC@365d（95%CI）及上述检验结果。总体KM曲线显示清晰的单调分离，提示模型长期风险分层能力良好。***

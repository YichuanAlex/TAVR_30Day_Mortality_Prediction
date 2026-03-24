**标题**  
- 第二部分·步骤5：LASSO Logistic 回归（变量选择）

**步骤要求**  
- 样本：全体样本（与步骤4一致）  
- 方法：所有连续变量Z分数标准化，LASSO Logistic 回归，10折交叉验证，选择λ₁se构建简约模型  
- 纳入：全部40个候选变量，连续变量使用步骤3后的最终形式  
- 预期结果：选中5–8个变量，覆盖多个信息域（临床＋实验室＋影像）
- 产出：表3（LASSO选中变量）、图2（交叉验证误差曲线）、图3（系数路径图）

**输出文件**  
- 交叉验证误差曲线: [fig2_LASSO_CV_curve.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig2_LASSO_CV_curve.png)  
- 系数路径图: [fig3_LASSO_coeff_paths.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig3_LASSO_coeff_paths.png)  
- LASSO选中变量（XLSX）: [table3_LASSO_selected_variables_dev.xlsx](file:///Users/jiangzixi/Downloads/TAVR/output_2/table3_LASSO_selected_variables_dev.xlsx)

**使用方法**  
- 阅读CV曲线及λ选择原则确认模型复杂度；结合系数路径图与选中变量表，确保信息域覆盖与临床可解释性。

**结果描述（学术写作）**  
- 惩罚化回归在控制过拟合的同时选出兼具统计稳健性与临床合理性的变量集合；简约模型维持较好判别力，便于应用与推广。***

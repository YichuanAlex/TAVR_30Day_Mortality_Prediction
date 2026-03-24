**标题**  
- 第一部分·步骤0：临床基线资料描述（按30天全因死亡分组）

**步骤要求**  
- 全部1684例样本全部纳入到统计。所有数据可调整，在EXCEL的第一行为变量名称和正常值单位范围。  
- 第一部分：各种评分的适用性评价。  
- 步骤0：临床基线资料描述（变量已标黑）  
- 以“30 天全因死亡（0/1）”分组，进行临床基线资料的统计描述。  
- 纳入变量为：1.性别（1男，2女）2.年龄 3.BMI 4.手术方式5.高血压6.糖尿病7.冠心病8.房颤9.高脂血症10.脑血管疾病11.呼吸功能不全12.慢性肾衰史13.主要病因（1主动脉瓣狭窄，2主动脉瓣关闭不全）14.吸烟史15.既往心衰住院16.肺动脉高压17.NYHA IV18.术前危重状态19.瓷化主动脉20.近期心肌梗死（已剔除）21.EF-术前末次22.左室舒张末径23.术前白蛋白24.术前C反应蛋白 25.EGFR 26.术前糖化血红蛋白 27.术前血小板28.术前白细胞总数 29.术前红细胞总数 30.术前氨基酸末端脑钠素前体 31.术前NLR(中/淋)32.术前全身炎症指数SII(板*中/淋)33.术前PLR(板/淋)34.术前LMR(淋/单) 35.术前CALLY指数（蛋*淋/C/10）36.主动脉瓣膜形态（BAV / TAV）37.重度钙化38.左冠脉开口高度39.右冠脉开口高度40.主动脉窦部直径（mm）41.左心室–主动脉夹角（°）

**输出文件**  
- 表0 基线特征（CSV）: [table0_baseline.csv](file:///Users/jiangzixi/Downloads/TAVR/output_1/table0_baseline.csv)  
- 表0 基线特征（XLSX）: [table0_baseline.xlsx](file:///Users/jiangzixi/Downloads/TAVR/output_1/table0_baseline.xlsx)  
- 字段汇总说明: [fields_summary.txt](file:///Users/jiangzixi/Downloads/TAVR/output_1/fields_summary.txt)  
- 图注/说明: [caption_table0_baseline.csv.txt](file:///Users/jiangzixi/Downloads/TAVR/output_1/captions/caption_table0_baseline.csv.txt), [caption_table0_baseline.xlsx.txt](file:///Users/jiangzixi/Downloads/TAVR/output_1/captions/caption_table0_baseline.xlsx.txt)

**使用方法**  
- 使用Excel或R/Python读取表格文件，按“30天死亡”分组查看各变量的频数/百分比与均值/中位数。  
- 参考字段汇总说明以理解每个变量含义、单位及取值范围。

**结果描述（学术写作）**  
- 基线特征按30天死亡结局分组进行统计与比较。分类变量以频数（百分比）报告，连续变量依分布采用均值±SD或中位数（IQR）。  
- P值仅用于描述组间差异，预期仅少量变量出现显著差异；总体特征显示两组在大多数临床指标上具有可比性，为后续模型构建提供合理基础。

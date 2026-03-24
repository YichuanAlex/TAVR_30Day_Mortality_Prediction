# TAVR 30-Day Mortality Prediction | TAVR 术后 30 天死亡风险预测

<div align="center">

**Medical Research Project | 医学研究项目**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Research](https://img.shields.io/badge/Research-Clinical%20Prediction%20Model-green.svg)]()

**Author | 作者**: YichuanAlex (Zixi Jiang)  
**Email | 邮箱**: jiangzixi1527435659@gmail.com  
**Last Updated | 最后更新**: 2026-03-24

</div>

---

## Table of Contents | 目录

- [Overview | 项目概述](#overview--项目概述)
- [Research Background | 研究背景](#research-background--研究背景)
- [Research Objectives | 研究目标](#research-objectives--研究目标)
- [Methodology | 研究方法](#methodology--研究方法)
- [Key Findings | 主要发现](#key-findings--主要发现)
- [Project Structure | 项目结构](#project-structure--项目结构)
- [Data and Code | 数据与代码](#data-and-code--数据与代码)
- [Installation and Usage | 安装与使用](#installation-and-usage--安装与使用)
- [Citation | 引用建议](#citation--引用建议)
- [License | 许可证](#license--许可证)
- [Contact | 联系方式](#contact--联系方式)

---

## Overview | 项目概述

**English:**  
This clinical prediction model project develops and validates risk assessment tools for 30-day all-cause mortality following Transcatheter Aortic Valve Replacement (TAVR). The research employs logistic regression, LASSO variable selection, restricted cubic splines (RCS), and comprehensive internal validation to construct accurate prognostic models.

**中文:**  
本临床预测模型项目开发并验证了经导管主动脉瓣置换术（TAVR）后 30 天全因死亡风险评估工具。研究采用逻辑回归、LASSO 变量选择、限制性立方样条（RCS）和全面的内部验证方法构建准确的预后模型。

---

## Research Background | 研究背景

**English:**  
TAVR has become the standard treatment for severe aortic stenosis, but post-operative mortality risk remains a critical concern. Accurate risk prediction models are essential for clinical decision-making, patient counseling, and quality improvement. This study addresses the need for validated risk assessment tools specific to TAVR populations.

**中文:**  
TAVR 已成为重度主动脉瓣狭窄的标准治疗方法，但术后死亡风险仍然是一个关键问题。准确的预测模型对于临床决策、患者咨询和质量改进至关重要。本研究解决了 TAVR 人群特异性风险评估工具的需求。

---

## Research Objectives | 研究目标

**English:**
1. Develop a TVT-like baseline risk model for 30-day mortality prediction
2. Identify key prognostic factors using LASSO regression
3. Validate model performance through bootstrap internal validation
4. Assess calibration and discrimination metrics
5. Compare model performance against existing risk scores
6. Create a nomogram for clinical application

**中文:**
1. 开发用于 30 天死亡预测的 TVT 样基线风险模型
2. 使用 LASSO 回归识别关键预后因素
3. 通过 bootstrap 内部验证验证模型性能
4. 评估校准和区分度指标
5. 与现有风险评分比较模型性能
6. 创建用于临床应用的列线图

---

## Methodology | 研究方法

### 1. Study Design | 研究设计

**English:**
- **Study Period**: 2014-2024
- **Sample Size**: 1684 TAVR patients
- **Outcome**: 30-day all-cause mortality
- **Design**: Retrospective cohort study with development and validation sets

**中文:**
- **研究期间**: 2014-2024 年
- **样本量**: 1684 名 TAVR 患者
- **结局**: 30 天全因死亡
- **设计**: 具有开发组和验证组的回顾性队列研究

### 2. Statistical Analysis | 统计分析

**English:**
- **Variable Selection**: LASSO regression with cross-validation
- **Model Building**: Multivariable logistic regression
- **Non-linearity Assessment**: Restricted cubic splines (RCS)
- **Internal Validation**: Bootstrap resampling (1000 iterations)
- **Performance Metrics**: AUC, calibration slope, intercept, Brier score
- **Model Comparison**: NRI (Net Reclassification Improvement), IDI (Integrated Discrimination Improvement)

**中文:**
- **变量选择**: 具有交叉验证的 LASSO 回归
- **模型构建**: 多变量逻辑回归
- **非线性评估**: 限制性立方样条（RCS）
- **内部验证**: Bootstrap 重抽样（1000 次迭代）
- **性能指标**: AUC、校准斜率、截距、Brier 评分
- **模型比较**: NRI（净重新分类改善）、IDI（综合判别改善）

---

## Key Findings | 主要发现

**English:**
1. **Predictive Factors**: Age, eGFR, NYHA IV, critical preoperative state, and non-femoral access identified as key predictors
2. **Model Performance**: Final model achieved excellent discrimination (AUC > 0.80) and good calibration
3. **Linear Assumptions**: RCS analysis confirmed linear relationships for age and eGFR with mortality risk
4. **Internal Validation**: Bootstrap validation demonstrated robust model performance with minimal overfitting
5. **Clinical Utility**: Nomogram provides practical tool for individualized risk estimation

**中文:**
1. **预测因素**: 年龄、eGFR、NYHA IV 级、术前危重状态和非股动脉入路被识别为关键预测因子
2. **模型性能**: 最终模型实现了优异的区分度（AUC > 0.80）和良好的校准度
3. **线性假设**: RCS 分析证实年龄和 eGFR 与死亡风险呈线性关系
4. **内部验证**: Bootstrap 验证证明模型性能稳健，过度拟合最小
5. **临床实用性**: 列线图为个体化风险评估提供实用工具

---

## Project Structure | 项目结构

```
TAVR/
│
├── README.md                              # Project documentation | 项目文档
├── TAVR_master_report.md                  # Master analysis report | 主分析报告
├── project_description.md                 # Detailed project description | 详细项目描述
│
├── dataset*.xlsx                          # Research datasets | 研究数据集
├── dataset_dev.xlsx                       # Development set | 开发集
├── dataset_val.xlsx                       # Validation set | 验证集
│
├── step_1/                                # Part 1: TVT-like model | 第 1 部分：TVT 样模型
│   └── run_analysis.py                    # Main analysis script | 主分析脚本
│
├── step_2/                                # Part 2: LASSO & final model | 第 2 部分：LASSO 和最终模型
│   └── run_step2.py                       # LASSO and model building | LASSO 和模型构建
│
├── step_3/                                # Part 3: Model application | 第 3 部分：模型应用
│   └── run_step3.py                       # Model deployment | 模型部署
│
├── output_1/                              # Part 1 outputs | 第 1 部分输出
│   ├── table0_baseline.xlsx               # Baseline characteristics | 基线特征
│   ├── fig1_ROC_TVT_like.png              # TVT-like model ROC | TVT 样模型 ROC
│   ├── figS1_RCS_Age.png                  # RCS for age | 年龄的 RCS
│   ├── figS2_RCS_eGFR.png                 # RCS for eGFR | eGFR 的 RCS
│   └── caption_*.txt                      # Figure/table captions | 图表说明
│
├── output_2/                              # Part 2 outputs | 第 2 部分输出
│   ├── table1_step2_*.xlsx                # Baseline by group | 分组基线
│   ├── table2_univariate_logistic.xlsx    # Univariate analysis | 单因素分析
│   ├── table3_LASSO_selected_variables.xlsx # LASSO results | LASSO 结果
│   ├── table4_final_model_logistic.xlsx   # Final model | 最终模型
│   ├── fig2_LASSO_CV_curve.png            # LASSO CV curve | LASSO 交叉验证曲线
│   ├── fig3_LASSO_coeff_paths.png         # LASSO coefficient paths | LASSO 系数路径
│   ├── fig4_ROC_final_model_*.png         # Final model ROC | 最终模型 ROC
│   ├── fig5_calibration_final_model_*.png # Calibration plots | 校准图
│   ├── fig6_nomogram.png                  # Nomogram | 列线图
│   └── final_model_meta.json              # Model metadata | 模型元数据
│
└── output_3/                              # Part 3 outputs | 第 3 部分输出
    └── ... (model application results)    # 模型应用结果
```

---

## Data and Code | 数据与代码

### Datasets | 数据集

**English:**
- **dataset.xlsx**: Primary dataset for Part 1 (1684 patients)
- **dataset_2.xlsx**: Dataset for Part 2 (development/validation split)
- **dataset_3.xlsx**: Dataset for Part 3 (model application)
- **Variables**: 40+ clinical variables including demographics, comorbidities, laboratory values, echocardiographic parameters

**中文:**
- **dataset.xlsx**: 第 1 部分主要数据集（1684 名患者）
- **dataset_2.xlsx**: 第 2 部分数据集（开发组/验证组拆分）
- **dataset_3.xlsx**: 第 3 部分数据集（模型应用）
- **变量**: 40+ 临床变量，包括人口统计学、合并症、实验室值、超声心动图参数

### Key Code Files | 关键代码文件

**English:**
- `step_1/run_analysis.py`: TVT-like model construction and bootstrap validation
- `step_2/run_step2.py`: LASSO variable selection, final model building, performance evaluation
- `step_3/run_step3.py`: Model deployment and clinical application

**中文:**
- `step_1/run_analysis.py`: TVT 样模型构建和 bootstrap 验证
- `step_2/run_step2.py`: LASSO 变量选择、最终模型构建、性能评估
- `step_3/run_step3.py`: 模型部署和临床应用

---

## Installation and Usage | 安装与使用

### Prerequisites | 前置条件

**English:**
- Python 3.8 or higher
- Required packages: pandas, numpy, scikit-learn, matplotlib, seaborn, lifelines
- Jupyter Notebook (optional)

**中文:**
- Python 3.8 或更高版本
- 所需包：pandas、numpy、scikit-learn、matplotlib、seaborn、lifelines
- Jupyter Notebook（可选）

### Installation Steps | 安装步骤

**English:**
```bash
# 1. Clone the repository
git clone https://github.com/YichuanAlex/TAVR.git

# 2. Navigate to project directory
cd TAVR

# 3. Install required packages
pip install pandas numpy scikit-learn matplotlib seaborn lifelines
```

**中文:**
```bash
# 1. 克隆仓库
git clone https://github.com/YichuanAlex/TAVR.git

# 2. 进入项目目录
cd TAVR

# 3. 安装所需包
pip install pandas numpy scikit-learn matplotlib seaborn lifelines
```

### Running the Analysis | 运行分析

**English:**
```bash
# Run Part 1 analysis (TVT-like model)
cd step_1
python run_analysis.py

# Run Part 2 analysis (LASSO & final model)
cd step_2
python run_step2.py

# Run Part 3 analysis (model application)
cd step_3
python run_step3.py
```

**中文:**
```bash
# 运行第 1 部分分析（TVT 样模型）
cd step_1
python run_analysis.py

# 运行第 2 部分分析（LASSO 和最终模型）
cd step_2
python run_step2.py

# 运行第 3 部分分析（模型应用）
cd step_3
python run_step3.py
```

---

## Citation | 引用建议

**English:**
```bibtex
@misc{jiang2026tavr,
  title={Development and Validation of a Prediction Model for 30-Day Mortality After Transcatheter Aortic Valve Replacement},
  author={Jiang, Zixi},
  year={2026},
  note={GitHub repository: https://github.com/YichuanAlex/TAVR}
}
```

**中文:**
```bibtex
@misc{jiang2026tavr,
  title={经导管主动脉瓣置换术后 30 天死亡预测模型的开发与验证},
  author={姜，子溪},
  year={2026},
  note={GitHub 仓库：https://github.com/YichuanAlex/TAVR}
}
```

---

## License | 许可证

**English:**
This project is licensed under the MIT License - see the LICENSE file for details.

**中文:**
本项目采用 MIT 许可证 - 详见 LICENSE 文件。

---

## Contact | 联系方式

**English:**
- **Author**: Zixi Jiang (YichuanAlex)
- **Email**: jiangzixi1527435659@gmail.com
- **LinkedIn**: https://www.linkedin.com/in/zixijiang/
- **GitHub**: https://github.com/YichuanAlex

**中文:**
- **作者**: 姜子溪 (YichuanAlex)
- **邮箱**: jiangzixi1527435659@gmail.com
- **领英**: https://www.linkedin.com/in/zixijiang/
- **GitHub**: https://github.com/YichuanAlex

---

## Keywords | 关键词

**English:**  
TAVR, Mortality Prediction, Risk Model, Logistic Regression, LASSO, Machine Learning, Clinical Decision Support, Cardiology

**中文:**  
TAVR、死亡预测、风险模型、逻辑回归、LASSO、机器学习、临床决策支持、心脏病学

---

<div align="center">

**Thank you for your interest in this research!**  
**感谢您对本研究的关注!**

⭐ **If you find this project helpful, please give it a star!**  
**如果您觉得本项目有帮助，请给个星星!**

</div>

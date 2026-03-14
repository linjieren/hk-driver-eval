# HK Driver AI Evaluation Dashboard

这是一个针对 **HK Driver (HyperSpot)** 项目开发的自动化模型评测工具。

### 核心功能
- **政府数据集成：** 模拟调用 `data.gov.hk` 实时接口。
- **LLM-as-a-Judge：** 自动根据 Scorecard（实时性、本地化、地理推理）进行打分。
- **版本回溯：** 记录从 Baseline 到 Production 的每一次优化路径。

### 如何运行
1. 将本项目推送到 GitHub。
2. 在 [Streamlit Cloud](https://share.streamlit.io/) 关联此仓库。

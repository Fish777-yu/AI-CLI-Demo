这是我在 openEuler 系统上独立开发的第一个大模型命令行问答工具。

本项目为了展示个人的工程能力成长，保留了从底层脚本到面向对象封装的三个迭代版本：

- **v1_basic.py**：初始版本。跑通了 API 鉴权与基础请求，但缺乏异常保护机制。
- **v2_robust.py**：进阶版本。加入了 `try-except` 异常捕获，防止网络中断导致程序崩溃，并增加了对话限制。
- **v3_oop.py**：**重构版本（最终版）**。采用面向对象（OOP）思想，将客户端初始化与对话逻辑封装为 `AIChatbot` 类，大幅提升了代码的可维护性与未来的扩展潜力（如未来接入 RAG 等）。

- **操作系统**：openEuler
- **编程语言**：Python 3
- **大模型 API**：DeepSeek API (兼容 OpenAI SDK)

- 支持命令行连续多轮对话。
- 利用 `openai` 库进行 API 鉴权与请求封装。
- 具备基础的异常处理能力。

1. 安装依赖：`pip install openai`
2. 修改 `qa_tool.py`，填入你自己的 API Key。
3. 运行程序：`python3 qa_tool.py`

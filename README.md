这是我在 openEuler 系统上独立开发的第一个大模型命令行问答工具。

- **操作系统**：openEuler
- **编程语言**：Python 3
- **大模型 API**：DeepSeek API (兼容 OpenAI SDK)

- 支持命令行连续多轮对话。
- 利用 `openai` 库进行 API 鉴权与请求封装。
- 具备基础的异常处理能力。

1. 安装依赖：`pip install openai`
2. 修改 `qa_tool.py`，填入你自己的 API Key。
3. 运行程序：`python3 qa_tool.py`

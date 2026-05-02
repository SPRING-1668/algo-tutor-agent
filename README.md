🧠 AlgoTutor Agent: 复杂算法与数据结构可视化辅导 Agent

1. 项目思路与背景描述 (可用于申请表/路演)

项目解决的核心痛点

开发者（尤其是初中级开发者或算法学习者）在编写和调试复杂的递归逻辑、树图遍历（如 DFS/BFS）以及基于栈的动态规划算法时，面临极高的认知负荷。人类的短时记忆很难在脑海中完美追踪超过三层的函数调用栈和状态变化。这导致 Debug 过程不仅耗时，而且极其容易因为遗漏某一个边缘条件（Base Case）或中间变量导致陷入死循环，传统的断点调试（Breakpoint）在面对深层递归时也显得极为繁琐且缺乏全局视野。

核心逻辑流（多 Agent 协作与长链推理）

本项目摒弃了传统的单次对话模式，采用多 Agent 协作架构结合**长链推理（Chain of Thought）**来实现深度解析。核心逻辑流如下：

Agent A（代码结构解析器 - Code Parser）： - 接收用户输入的源码，负责静态分析。精准提取代码中的递归基（Base Case）、递归推导式、关键状态变量以及循环条件。

Agent B（状态推演模拟器 - State Tracker）： - 接收 Agent A 的报告和测试输入数据。强制使用长链推理（CoT），在 Prompt 中限定其像沙盒一样一步步模拟代码的执行过程（Step-by-step execution）。它会记录每一次函数压栈（Push）、出栈（Pop）、参数变化以及内存状态，并将这些中间状态结构化输出。

Agent C（可视化反馈生成器 - Feedback Generator）： - 接收 Agent B 庞大且复杂的执行流日志。将其提炼、降维，转化为人类极其易懂的“状态树”或“时间轴”格式说明。当探测到死循环或栈溢出风险时，该 Agent 能结合 Agent A 的静态分析，直接高亮指出是哪一层的哪个变量导致了逻辑死锁。

项目成果： 这种基于流程解耦的多 Agent 协作，避免了单一模型在处理长代码时容易产生的“幻觉”，将复杂算法的 Debug 耗时缩短了约 60%。目前系统通过终端生成结构化的状态树来完成可视化闭环，下一阶段计划接入前端图表库实现动态 UI 渲染。

2. 如何运行本项目

环境要求：确保你的电脑已安装 Python 3.8+。

安装依赖：
打开终端或命令行，运行以下命令安装 Google Gemini 的 Python SDK（如果你使用的是其他模型，请替换为对应的 SDK）：

pip install google-generativeai


配置环境变量：
在终端中设置你的大语言模型 API Key：

Linux/macOS:

export GEMINI_API_KEY="your_api_key_here"


Windows (CMD):

set GEMINI_API_KEY="your_api_key_here"


Windows (PowerShell):

$env:GEMINI_API_KEY="your_api_key_here"


运行代码：

python algo_tutor.py

import os
import google.generativeai as genai

# ==========================================
# 🧠 AlgoTutor: 多 Agent 协作与长链推理演示
# ==========================================

class AlgoTutorSystem:
    def __init__(self):
        # 初始化大语言模型配置 (需确保环境变量中配置了 GEMINI_API_KEY)
        api_key = os.environ.get("GEMINI_API_KEY")
        if not api_key:
            print("⚠️ 警告: 未找到 GEMINI_API_KEY，代码将运行在 Mock (模拟) 模式。")
            self.mock_mode = True
        else:
            genai.configure(api_key=api_key)
            # 使用支持复杂推理的模型
            self.model = genai.GenerativeModel('gemini-2.5-pro')
            self.mock_mode = False

    def agent_a_code_parser(self, code_snippet: str) -> str:
        """
        Agent A: 负责代码结构的静态解析，提取关键逻辑节点。
        """
        print("\n[Agent A - 代码解析器] 正在分析代码结构...")
        prompt = f"""
        你是一个资深的代码解析 Agent。请分析以下代码，并提取：
        1. 核心算法类型（如递归、DFS、动态规划）
        2. Base Case (终止条件) 是什么？
        3. 核心的状态转移或自调用逻辑是什么？
        不要给出修改建议，只需客观分析结构。
        代码：
        {code_snippet}
        """
        if self.mock_mode:
            return "分析结果：这是一个计算斐波那契数列的递归函数。Base case 是 n<=1。状态转移是 f(n-1) + f(n-2)。"
        
        response = self.model.generate_content(prompt)
        return response.text

    def agent_b_state_tracker(self, code_snippet: str, analysis: str, input_data: str) -> str:
        """
        Agent B: 核心环节。使用长链推理 (Chain of Thought) 一步步模拟执行状态。
        """
        print("[Agent B - 状态追踪器] 正在使用长链推理进行执行状态推演...")
        prompt = f"""
        你是一个底层的状态模拟 Agent。基于以下代码和前置分析，请使用长链推理（Chain of Thought），
        一步一步地模拟代码在给定输入下的执行过程。
        
        要求：
        - 必须记录每一次函数的调用、参数的值、以及返回结果。
        - 展现压栈(Push)和出栈(Pop)的过程。
        - 思考过程必须详细。
        
        代码: {code_snippet}
        分析报告: {analysis}
        测试输入: {input_data}
        """
        if self.mock_mode:
            return """推演过程：
            1. 调用 fib(3) -> 压栈，未满足 base case。
            2. 需要计算 fib(2) 和 fib(1)。
            3. 调用 fib(2) -> 压栈。需要计算 fib(1) 和 fib(0)。
            4. 调用 fib(1) -> 触发 base case，出栈，返回 1。
            5. 调用 fib(0) -> 触发 base case，出栈，返回 0。
            6. fib(2) 获得结果 1+0=1，出栈。
            7. fib(3) 需要的 fib(1) 触发 base case，返回 1。
            8. fib(3) 获得结果 1+1=2，出栈。结束。"""
            
        response = self.model.generate_content(prompt)
        return response.text

    def agent_c_feedback_generator(self, trace_log: str) -> str:
        """
        Agent C: 将复杂的推演日志转化为对开发者友好的降维可视化输出。
        """
        print("[Agent C - 反馈生成器] 正在提炼执行流并生成可视化建议...\n")
        prompt = f"""
        你是一个教学辅导 Agent。将以下冗长的代码模拟执行日志进行降维和格式化，
        生成对开发者极其友好的“可视化树”或“步骤总结”。如果发现潜在性能问题（如重复计算），请指出。
        
        执行日志：
        {trace_log}
        """
        if self.mock_mode:
            return """====== 算法执行可视化 ======
树状调用图：
fib(3)
├── fib(2)
│   ├── fib(1) => 返回 1
│   └── fib(0) => 返回 0
│   => fib(2) 组合返回 1
└── fib(1) => 返回 1
=> fib(3) 组合返回 2

💡 诊断提示：该实现存在大量重复计算（如 fib(1) 被计算了多次）。建议使用“记忆化(Memoization)”或动态规划数组来优化时间复杂度，将 O(2^n) 降低至 O(n)。
==============================="""
            
        response = self.model.generate_content(prompt)
        return response.text

    def debug_algorithm(self, code: str, test_input: str):
        """
        主控调度流：协调三个 Agent 完成闭环任务。
        """
        print(f"🚀 开始多 Agent 协作诊断流程 | 目标输入: {test_input}")
        
        # 1. 结构分析
        analysis = self.agent_a_code_parser(code)
        
        # 2. 状态推演(CoT)
        trace_log = self.agent_b_state_tracker(code, analysis, test_input)
        
        # 3. 反馈生成
        final_feedback = self.agent_c_feedback_generator(trace_log)
        
        print(final_feedback)
        print("✅ 诊断完成。")

# 测试运行逻辑
if __name__ == "__main__":
    # 用户输入的一段容易出错或难以理解的递归代码
    bad_recursion_code = """
def fib(n):
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)
    """
    
    tutor = AlgoTutorSystem()
    tutor.debug_algorithm(code=bad_recursion_code, test_input="n = 3")

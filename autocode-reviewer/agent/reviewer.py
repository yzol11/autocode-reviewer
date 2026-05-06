from core.llm_api import LLMEngine

class ReviewerAgent:
    def __init__(self):
        self.llm = LLMEngine()
        self.system_prompt = """
        You are an expert Senior Software Engineer. 
        Your task is to conduct a deep code review on the provided Git Diff.
        Please analyze the logic, identify potential bugs, memory leaks, and bad code smells.
        Output your review in a structured Markdown format.
        """

    def analyze_diff(self, git_diff: str) -> str:
        """
        接收代码变更记录，进行长链推理审查
        注意：真实场景下这里的 git_diff 可能长达数万 tokens
        """
        print("[Reviewer Agent] 开始解析代码变更并执行长链推理审查...")
        user_prompt = f"Please review the following code changes:\n\n
```diff\n{git_diff}\n```"
        
        # 审查任务需要较高的确定性，temperature 设低一点
        report = self.llm.generate_response(
            system_prompt=self.system_prompt, 
            user_prompt=user_prompt,
            temperature=0.2
        )
        return report

from core.llm_api import LLMEngine

class DocGenAgent:
    def __init__(self):
        self.llm = LLMEngine()
        self.system_prompt = """
        You are an expert Technical Writer.
        Your task is to generate comprehensive docstrings and documentation for the provided raw code.
        Focus on explaining *why* the code does what it does, not just *what* it does.
        """

    def generate_docstrings(self, raw_code: str) -> str:
        """
        接收纯代码，为其生成标准的文档注释
        """
        print("[Doc-Gen Agent] 开始为新代码反向生成技术文档...")
        user_prompt = f"Please add standard docstrings to the following Python code:\n\n```python\n{raw_code}\n```"
        
        documented_code = self.llm.generate_response(
            system_prompt=self.system_prompt, 
            user_prompt=user_prompt,
            temperature=0.3
        )
        return documented_code

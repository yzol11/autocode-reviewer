import os
import openai

class LLMEngine:
    def __init__(self, model_name="gpt-4o-mini"):
        # 实际使用时，请在环境变量中配置你的 API KEY
        self.api_key = os.getenv("LLM_API_KEY", "your-placeholder-key")
        self.base_url = os.getenv("LLM_BASE_URL", "https://api.openai.com/v1")
        self.model_name = model_name
        
        # 初始化客户端
        self.client = openai.OpenAI(
            api_key=self.api_key,
            base_url=self.base_url
        )

    def generate_response(self, system_prompt: str, user_prompt: str, temperature: float = 0.3) -> str:
        """执行大模型调用的核心方法"""
        try:
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=temperature
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error communicating with LLM API: {str(e)}"

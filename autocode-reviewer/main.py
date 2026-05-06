import os
from agent.reviewer import ReviewerAgent
from agent.doc_gen import DocGenAgent

# ==========================================
# 模拟测试数据 (Dummy Data)
# ==========================================

# 1. 模拟一段从 GitHub Webhook 抓取到的带有缺陷的 Git Diff
# 这里的缺陷是使用了可变对象 [] 作为默认参数，大模型通常能精准抓出这个 Bug
DUMMY_GIT_DIFF = """
--- a/src/data_processor.py
+++ b/src/data_processor.py
@@ -12,4 +12,8 @@
- def process_user_data(user_data):
-     pass
+ def process_user_data(user_list=[]):
+     # Process users
+     for user in user_list:
+         db.save(user)
+     return True
"""

# 2. 模拟一段经过修改后，需要生成技术文档的纯净代码
RAW_CODE_TO_DOCUMENT = """
def process_user_data(user_list=None):
    if user_list is None:
        user_list = []
    
    success_count = 0
    for user in user_list:
        if db.save(user):
            success_count += 1
            
    return success_count
"""

# ==========================================
# 主流程流转 (Workflow)
# ==========================================

def main():
    print("🚀 AutoCode-Reviewer 引擎启动...\n")
    print("-" * 50)
    
    # 阶段 1：代码审查 Agent 工作
    print("👀 [阶段 1] 触发 Reviewer Agent...")
    reviewer = ReviewerAgent()
    
    # 注意：运行前请确保配置了正确的环境变量
    # export LLM_API_KEY="your_api_key_here"
    # export LLM_BASE_URL="https://api.openai.com/v1" (如果你使用代理或其他模型，请修改此项)
    
    if os.getenv("LLM_API_KEY") == "your-placeholder-key" or not os.getenv("LLM_API_KEY"):
        print("⚠️ 警告：未检测到真实的 LLM_API_KEY，正在使用模拟输出（演示模式）。请在生产环境中配置真实密钥。")
        print("\n[Mock Review Report]")
        print("🔴 **Bug 预警**: 发现了可变默认参数 `user_list=[]`，这可能导致内存泄漏或跨调用数据污染。")
        print("🟢 **建议**: 请将其修改为 `user_list=None` 并在函数体内初始化。")
    else:
        review_report = reviewer.analyze_diff(DUMMY_GIT_DIFF)
        print("\n📝 审查报告结果：\n")
        print(review_report)

    print("\n" + "-" * 50)
    
    # 阶段 2：文档生成 Agent 工作
    print("✍️ [阶段 2] 代码已修复，触发 Doc-Gen Agent 生成技术文档...")
    doc_agent = DocGenAgent()
    
    if os.getenv("LLM_API_KEY") == "your-placeholder-key" or not os.getenv("LLM_API_KEY"):
        print("⚠️ 警告：演示模式。")
        print("\n[Mock Documentation]")
        print('"""')
        print("处理用户数据列表并将其保存至数据库。")
        print("\nArgs:")
        print("    user_list (list, optional): 待处理的用户数据列表。默认为 None。")
        print("\nReturns:")
        print("    int: 成功保存到数据库的用户数量。")
        print('"""')
    else:
        doc_result = doc_agent.generate_docstrings(RAW_CODE_TO_DOCUMENT)
        print("\n📄 生成的文档与注释：\n")
        print(doc_result)
        
    print("\n✅ AutoCode-Reviewer 流程执行完毕。")

if __name__ == "__main__":
    main()

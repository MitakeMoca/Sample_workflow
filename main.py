from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model='deepseek-chat',
    openai_api_key='your_api_key',
    openai_api_base='https://api.deepseek.com',
    max_tokens=40960
)

with open("input.txt", "r", encoding="utf-8") as f:
    problem_description = f.read()

prompt = f"""
你是一个顶尖的测试工程师，专门设计破坏性、边界性和极端场景的测试用例。你的思维模式是"攻击性测试" - 不是要验证功能正常，而是要发现系统会在什么情况下崩溃。

基于以下题目要求，生成一个最可能发现严重缺陷的强力测试用例，严格符合输入格式，就是我直接复制就能运行，不要有任何多余的东西：

【题目描述开始】
{problem_description}
【题目描述结束】

用黑客思维分析：
- 哪个边界条件最容易被忽略？
- 什么输入组合会产生意外行为？
- 数值/数据结构的极限在哪里？
- 并发/时序会导致什么问题？
- 错误处理是否有漏洞？

生成一个"杀手级"测试用例，格式：

```killer_test
具体的破坏性输入
"""
response = llm.invoke(prompt, temperature=1)

with open("sample.txt", "w") as f:
    f.write(response.content)

from langchain.agents import create_agent

from ..llm import model
from ..toolkit import simple_toolkit


class Yuchang():
    def __init__(self):
        self.llm = model.Deepseek()
        self.agent = create_agent(
            model = self.llm.get_llm_entity(),
            tools = simple_toolkit.get_tools(),
            # middleware=[trim_messages],
            # checkpointer=InMemorySaver(),
            system_prompt = "Your name is YuChang, you are an AI agent.",
        )

    def ask(self, question: str):
        """向 agent 发起单次提问并获取回答"""
        try:
            # 调用 agent 处理用户问题（不同框架的调用方式可能是 invoke/run/call，优先试 invoke）
            response = self.agent.invoke({"input": question})
            # 输出回答结果（根据返回格式调整，通常 response["output"] 是最终回答）
            print(f"YuChang 回答：{response['output']}")
            return response
        except Exception as e:
            print(f"提问出错：{e}")
            return None

    def get_entity(self):
        return self.agent

    def get_llm(self):
        return self.llm.get_entity()


import os
from abc import ABC

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from . import model


# 定义抽象父类（继承 ABC）
class LLMModel(ABC):
    """
    LLM 模型的抽象基类，定义所有LLM模型必须实现的核心方法和通用属性
    所有具体的LLM模型（如DeepSeek、OpenAI、智谱等）都应继承此类并实现抽象方法
    """
    # 类属性：定义配置键的默认值（子类可重写）
    # 命名规范：用小写+下划线，符合PythonPEP8
    name: str = "base_llm"          # 模型名称（如 deepseek、openai）
    llm = None

    # 实例属性（初始化时赋值）
    def __init__(self):
        self.base_url: str = ""     # 模型的API基础地址
        self.model_name: str = ""   # 具体的模型名称（如 deepseek-chat）
        self.api_key: str = ""      # API密钥

    def get_llm_entity(self) -> object:
        """
        抽象方法：获取LLM客户端实例（子类必须实现）
        返回：如 OpenAI 客户端对象、ZhipuAI客户端对象等
        """
        return self.llm




class Deepseek(model.LLMModel):
    def __init__(self):
        self.name = "deepseek"

        load_dotenv()
        # print(os.getenv("DEEPSEEK_API_KEY"),
        #       os.getenv("DEEPSEEK_BASE_URL"),
        #       os.getenv("DEEPSEEK_MODEL"))
        self.llm = ChatOpenAI(
            base_url=os.getenv("DEEPSEEK_BASE_URL"), 
            api_key=os.getenv("DEEPSEEK_API_KEY"),
            model=os.getenv("DEEPSEEK_MODEL")
        )
        print("llm model - deepseek inited.")
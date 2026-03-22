from datetime import datetime
from zoneinfo import ZoneInfo

from langchain.tools import tool


def get_tools():
    return [get_current_datetime]

@tool()
def get_current_datetime():
    """
    获取当前的日期和时间
    """
    # 东八区
    tz_asia_shanghai = ZoneInfo("Asia/Shanghai")
    # 当前日期时间
    current_utc8 = datetime.now(tz_asia_shanghai)
    # 格式化
    formatted_utc8 = current_utc8.strftime("%Y-%m-%d %H:%M:%S")
    print(f"get_current_datetime called: {formatted_utc8}")
    return formatted_utc8
import re

# 从字符串中提取花括号内的内容
def extract_guid(text):
    """
    从输入的字符串中提取花括号内的内容
    """
    pattern = r'\{([^}]+)\}'
    match = re.search(pattern, text)
    if match:
        return match.group(1)
    return text  # 如果没有花括号，直接返回原字符串
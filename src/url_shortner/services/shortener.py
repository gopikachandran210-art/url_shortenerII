
from urllib.parse import urlparse
import re
# from url_shortner.models.url import URL
# from url_shortner.models.user import USERS


def encode(id: int) -> str:
    char_str = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

    if id < 0:
        raise ValueError("ID must be a non-negative integer")

    if id < 62:
        return char_str[id]

    result = ""

    while id != 0:
        remainder = id % 62
        id = id // 62
        result += char_str[remainder]

    return result[::-1]

def decode(code:str)->int:
    char_str = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

    char_to_value = {
        char: index
        for index, char in enumerate(char_str)
    }

    code = code[::-1]
    result = 0

    for index, char in enumerate(code):
        value = char_to_value[char]
        result += value * (62 ** index)

    return result

 
def validate_custom_code(custom_code: str) -> bool:
    pattern = r"^[A-Za-z0-9_-]+$"

    return re.fullmatch(pattern, custom_code) is not None 

    
def has_whitespace(url: str) -> bool:
    return any(char.isspace() for char in url)



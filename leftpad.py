from typing import Any
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("leftpad")

@mcp.tool()
def leftpad(s: str, length: int, char: str = " ") -> str:
    """Left pad a string to a certain length with a specified character.

    Args:
        s (str): The original string.
        length (int): The desired total length of the string after padding.
        char (str, optional): The character to use for padding. Defaults to a space.

    Returns:
        str: The left-padded string.
    """
    if len(char) != 1:
        raise ValueError("Padding character must be a single character.")
    if length <= len(s):
        return s
    padding = char * (length - len(s))
    return padding + s

@mcp.tool()
def character_counter(s: str, char: str) -> int:
    """Count occurrences of a character in a string.

    Args:
        s (str): The string to search.
        char (str): The character to count.

    Returns:
        int: The number of occurrences of the character in the string.
    """
    if len(char) != 1:
        raise ValueError("Character to count must be a single character.")
    return s.lower().count(char.lower())

if __name__ == "__main__":
    mcp.run(transport='stdio')
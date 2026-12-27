from enum import Enum

from htmlnode import ParentNode
from inline_markdown import text_to_textnodes
from textnode import TextNode, TextType, text_node_to_html_node


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


# PREVIOUS LESSON: Split Blocks

def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")
    result = []

    for block in blocks:
        block = block.strip()

        if block:
            result.append(block)

    return result


# PREVIOUS LESSON: Block Types

def block_to_block_type(block):
    lines = block.split("\n")

    for i in range(1, 7):
        if block.startswith("#" * i + " "):
            return BlockType.HEADING

    if len(lines) >= 2 and lines[0] == "```" and lines[-1] == "```":
        return BlockType.CODE

    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    if all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST

    if all(
        line.startswith(f"{i + 1}. ")
        for i, line in enumerate(lines)
    ):
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH


# NEW LESSON: Block to HTML

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    children = []

    for block in blocks:
        children.append(block_to_html_node(block))

    return ParentNode("div", children)


def block_to_html_node(block):
    block_type = block_to_block_type(block)

    if block_type == BlockType.PARAGRAPH:
        return paragraph_to_html_node(block)

    if block_type == BlockType.HEADING:
        return heading_to_html_node(block)

    if block_type == BlockType.CODE:
        return code_to_html_node(block)

    if block_type == BlockType.QUOTE:
        return quote_to_html_node(block)

    if block_type == BlockType.UNORDERED_LIST:
        return unordered_list_to_html_node(block)

    if block_type == BlockType.ORDERED_LIST:
        return ordered_list_to_html_node(block)

    raise ValueError("Invalid block type")


def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    children = []

    for text_node in text_nodes:
        children.append(text_node_to_html_node(text_node))

    return children


def paragraph_to_html_node(block):
    lines = block.split("\n")
    text = " ".join(lines)

    return ParentNode("p", text_to_children(text))


def heading_to_html_node(block):
    level = 0

    for char in block:
        if char == "#":
            level += 1
        else:
            break

    text = block[level + 1:]

    return ParentNode(f"h{level}", text_to_children(text))


def code_to_html_node(block):
    text = block[4:-3]
    text_node = TextNode(text, TextType.CODE)
    code_node = text_node_to_html_node(text_node)

    return ParentNode("pre", [code_node])


def quote_to_html_node(block):
    lines = block.split("\n")
    quote_lines = []

    for line in lines:
        quote_lines.append(line[1:].lstrip())

    text = " ".join(quote_lines)

    return ParentNode("blockquote", text_to_children(text))


def unordered_list_to_html_node(block):
    items = block.split("\n")
    children = []

    for item in items:
        text = item[2:]
        children.append(
            ParentNode("li", text_to_children(text))
        )

    return ParentNode("ul", children)


def ordered_list_to_html_node(block):
    items = block.split("\n")
    children = []

    for item in items:
        text = item.split(". ", 1)[1]
        children.append(
            ParentNode("li", text_to_children(text))
        )

    return ParentNode("ol", children)

from enum import Enum
from htmlnode import ParentNode
from textnode import TextNode, TextType, text_node_to_html_node
from splitter import text_to_textnodes


class BlockType(Enum):

    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def markdown_to_blocks(markdown):
    strip_lines = markdown.strip().split('\n\n')

    clean_lines = []
    for line in strip_lines:
        newline = ""
        if line == "":
            continue
        elif line.startswith("\n"):
            newline = line[1:]
            clean_lines.append(newline)
        else:
            clean_lines.append(line)

    return clean_lines


def block_to_block_type(markdown):
    lines = markdown.split('\n')
    if lines[0].startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    if lines[0].startswith("```") and lines[-1].startswith("```"):
        return BlockType.CODE

    for line in lines:
        if not line.startswith(">"):
            break
    else:
        return BlockType.QUOTE

    for line in lines:
        if not line.startswith("- "):
            break
    else:
        return BlockType.UNORDERED_LIST

    count = 1
    for line in lines:
        if not line.startswith(f"{count}. "):
            break
        count += 1
    else:
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH


def text_to_children(text):
    children = []
    text_nodes = text_to_textnodes(text)
    for text_node in text_nodes:
        html_node = text_node_to_html_node(text_node)
        children.append(html_node)
    return children


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    children = []
    for block in blocks:
        type_block = block_to_block_type(block)
        if type_block == BlockType.HEADING:
            count = 0
            for char in block:
                if char == "#":
                    count += 1
                else:
                    break
            text = block[count + 1:]
            tag = f"h{count}"
            node = ParentNode(tag=tag, children=text_to_children(text))

        elif type_block == BlockType.PARAGRAPH:
            lines = block.split("\n")
            paragraph = " ".join(lines)
            tag = "p"
            node = ParentNode(tag=tag, children=text_to_children(paragraph))

        elif type_block == BlockType.QUOTE:
            lines = block.split("\n")
            new_lines = []
            for line in lines:
                new_lines.append(line.lstrip(">").strip())

            content = " ".join(new_lines)
            node = ParentNode(tag="blockquote", children=text_to_children(content))

        elif type_block == BlockType.UNORDERED_LIST:
            items = block.split("\n")
            li_nodes = []

            for item in items:
                text = item[2:]
                li_nodes.append(ParentNode(tag="li", children=text_to_children(text)))
            node = ParentNode(tag="ul", children=li_nodes)
        elif type_block == BlockType.ORDERED_LIST:
            items = block.split("\n")
            ol_nodes = []

            for item in items:
                text = item[3:]
                ol_nodes.append(ParentNode(tag="li", children=text_to_children(text)))
            node = ParentNode(tag="ol", children=ol_nodes)
        elif type_block == BlockType.CODE:
            text = block[4: -3]
            code_text_line = TextNode(text, TextType.TEXT)
            code_html_node = text_node_to_html_node(code_text_line)
            code = ParentNode(tag="code", children=[code_html_node])
            node = ParentNode(tag="pre", children=[code])

        children.append(node)
    return ParentNode(tag="div", children=children)

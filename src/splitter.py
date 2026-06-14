from textnode import TextType, TextNode
import re


def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        delimit_list = node.text.split(delimiter)
        if len(delimit_list) % 2 == 0:
            raise Exception("Invalid markdown syntax")
        for i in range(len(delimit_list)):
            if delimit_list[i] == "":
                continue
            if i % 2 == 0:
                normal_type = delimit_list[i]
                node = TextNode(normal_type, TextType.TEXT)
                new_nodes.append(node)
            else:
                special_type = delimit_list[i]
                node = TextNode(special_type, text_type)
                new_nodes.append(node)

    return new_nodes


def split_nodes_image(old_nodes):
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        original_text = old_node.text
        images_text = extract_markdown_images(original_text)
        if len(images_text) == 0:
            new_nodes.append(old_node)
            continue
        for image in images_text:

            alt = image[0]
            url = image[1]
            section = original_text.split(f"![{alt}]({url})", 1)

            if section[0]:
                new_nodes.append(TextNode(section[0], TextType.TEXT))
            new_nodes.append(TextNode(alt, TextType.IMAGE, url))
            original_text = section[1]
        if original_text:
            new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes


def split_nodes_link(old_nodes):
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        original_text = old_node.text
        links_text = extract_markdown_links(original_text)
        if len(links_text) == 0:
            new_nodes.append(old_node)
            continue
        for link_text in links_text:
            alt = link_text[0]
            url = link_text[1]
            section = original_text.split(f"[{alt}]({url})", 1)
            if section[0]:
                new_nodes.append(TextNode(section[0], TextType.TEXT))
            new_nodes.append(TextNode(alt, TextType.LINK, url))
            original_text = section[1]
        if original_text:
            new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes


def extract_markdown_images(text):
    matches = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches


def extract_markdown_links(text):
    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches


def text_to_textnodes(text):
    new_list = []

    new_list.append(TextNode(text, TextType.TEXT))
    bold_comp = split_nodes_delimiter(new_list, "**", TextType.BOLD)
    italic_comp = split_nodes_delimiter(bold_comp, "_", TextType.ITALIC)
    code_comp = split_nodes_delimiter(italic_comp, "`", TextType.CODE)
    image_comp = split_nodes_image(code_comp)
    link_comp = split_nodes_link(image_comp)

    return link_comp

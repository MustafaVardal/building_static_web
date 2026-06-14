import unittest
from markdown_blocks import markdown_to_blocks, block_to_block_type, markdown_to_html_node
from markdown_blocks import BlockType
from textnode import TextNode, TextType, text_node_to_html_node
from htmlnode import HTMLNode


class TestMarkdown(unittest.TestCase):

    def test_markdown_to_blocks(self):

        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, [

            "This is **bolded** paragraph",
            "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
            "- This is a list\n- with items",

        ],
        )

    def test_is_heading(self):
        md = "# THIS IS HEADING"
        for i in range(1, 7):
            md = "#" * i + " Heading"
            blocks = block_to_block_type(md)
            self.assertEqual(blocks, BlockType.HEADING)

    def test_is_paragraph(self):
        md = "This is regular paragrah line."

        blocks = block_to_block_type(md)

        self.assertEqual(blocks, BlockType.PARAGRAPH)

    def test_is_multiline_code(self):
        md = "``` import unittest ```"
        blocks = block_to_block_type(md)

        self.assertEqual(blocks, BlockType.CODE)

    def test_is_queto_block(self):
        md = """> Eureka, Eureka!
> Money, Money, Money
> Coding just a fun."""
        blocks = block_to_block_type(md)

        self.assertEqual(blocks, BlockType.QUOTE)

    def test_is_not_queto_block(self):
        md = """Eureka, Eureka!\nMoney, Money, Money\nCoding just a fun."""
        blocks = block_to_block_type(md)
        self.assertEqual(blocks, BlockType.PARAGRAPH)

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

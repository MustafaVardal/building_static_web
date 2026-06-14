import unittest
from htmlnode import HTMLNode, LeafNode


class TestHTMLNode(unittest.TestCase):

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = HTMLNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = HTMLNode("span", [grandchild_node])
        parent_node = HTMLNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_with_nochild(self):
        parent_node = HTMLNode("div", None)

        with self.assertRaises(ValueError):
            parent_node.to_html()

    def test_to_html_with_no_tag(self):
        grand_child = LeafNode("b", "grandchild")
        child_node = HTMLNode("div", [grand_child])
        parent_node = HTMLNode(None, [child_node])

        with self.assertRaises(ValueError):
            parent_node.to_html()

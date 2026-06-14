import unittest
from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
    
    def test_prompt_to_html(self):
        node = HTMLNode("a", "click", None, None)
        self.assertEqual(node.props_to_html(), "")
    def test_single_att(self):

        node = HTMLNode("a", "click", None, {"href": "https://google.com"})

        self.assertEqual(node.props_to_html(), ' href="https://google.com"')

    def test_two_att(self):
        node = HTMLNode("a", "click", None, {"href": "https://google.com", "target": "_blank"})

        self.assertEqual(node.props_to_html(), ' href="https://google.com" target="_blank"')

if __name__== "__main__":
    unittest.main()

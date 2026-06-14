import unittest
from htmlnode import LeafNode


class TestLeafNode(unittest.TestCase):

    def test_not_value(self):
        leaf_node = LeafNode("a", None, {"href": "https://bootdotdev.io"})

        with self.assertRaises(ValueError):
            leaf_node.to_html()

    def test_not_tag(self):
        leaf_node = LeafNode(None, "Hello, badbuddy!")
        self.assertEqual(leaf_node.to_html(), "Hello, badbuddy!")

    def test_val_tag(self):
        leaf_node = LeafNode("a", "Hello!", {"href": "https://bootdev.com"})
        res = f'<a href="https://bootdev.com">Hello!</a>'
        self.assertEquals(leaf_node.to_html(), res)


if __name__ == "__main__":
    unittest.main()

import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):

    def test_no_props(self):
        node = HTMLNode()
        self.assertEqual(node.props_to_html(), "")

    def test_one_prop(self):
        node = HTMLNode(props={"href": "google.com"})
        self.assertEqual(
            node.props_to_html(),
            ' href="google.com"'
        )

    def test_multiple_props(self):
        node = HTMLNode(props={
            "href": "google.com",
            "target": "_blank"
        })
        self.assertEqual(
            node.props_to_html(),
            ' href="google.com" target="_blank"'
        )

    def test_leaf_paragraph(self):
        node = LeafNode("p", "Hello")
        self.assertEqual(node.to_html(), "<p>Hello</p>")
    
    def test_leaf_bold(self):
        node = LeafNode("b", "Hello")
        self.assertEqual(node.to_html(), "<b>Hello</b>")
    
    def test_leaf_no_tag(self):
        node = LeafNode(None, "Hello")
        self.assertEqual(node.to_html(), "Hello")
    
    def test_leaf_no_value(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_parent_one_child(self):
        node = ParentNode("div", [LeafNode("b", "Hello")])
        self.assertEqual(node.to_html(), "<div><b>Hello</b></div>")
    
    def test_parent_nested(self):
        child = ParentNode("p", [LeafNode("b", "Hello")])
        node = ParentNode("div", [child])
        self.assertEqual(
            node.to_html(),
            "<div><p><b>Hello</b></p></div>"
        )
    
    def test_parent_multiple_children(self):
        node = ParentNode("p", [
            LeafNode("b", "Hello"),
            LeafNode("i", "World")
        ])
        self.assertEqual(
            node.to_html(),
            "<p><b>Hello</b><i>World</i></p>"
        )
    
    def test_parent_no_tag(self):
        node = ParentNode(None, [LeafNode("b", "Hello")])
        with self.assertRaises(ValueError):
            node.to_html()
    
    def test_parent_no_children(self):
        node = ParentNode("div", None)
        with self.assertRaises(ValueError):
            node.to_html()


if __name__ == "__main__":
    unittest.main()

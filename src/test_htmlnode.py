import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):

    def test_props(self):
        node = HTMLNode("a", "Boot.dev", None, {"href": "https://boot.dev"})
        self.assertEqual(node.props_to_html(), ' href="https://boot.dev"')

    def test_props_none(self):
        node = HTMLNode("span", "Boots")
        node2 = HTMLNode("span", "Boots", None, {})
        self.assertEqual(node.props_to_html(), "")
        self.assertEqual(node2.props_to_html(), "")

    def test_children(self):
        child = HTMLNode("span", "hello")
        parent = HTMLNode("div", children=[child])
        self.assertEqual(len(parent.children), 1)
        self.assertEqual(parent.children[0], child)
        self.assertEqual(parent.children[0].tag, "span")

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_b(self):
        node = LeafNode("b", "Hello, world!")
        self.assertEqual(node.to_html(), "<b>Hello, world!</b>")

    def test_leaf_to_html_props(self):
        node = LeafNode("a", "Click Me!", {"href": "https://boot.dev"})
        self.assertEqual(node.to_html(), '<a href="https://boot.dev">Click Me!</a>')

    def test_leaf_no_value(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_leaf_no_tag(self):
        node = LeafNode(None, "Just some text")
        self.assertEqual(node.to_html(), "Just some text")

    def test_parent_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_parent_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_parent_no_children(self):
        parent = ParentNode("p", None)
        with self.assertRaises(ValueError):
            parent.to_html()

    def test_parent_no_tag(self):
        child = LeafNode("b", "bold text")
        parent = ParentNode(None, [child])
        with self.assertRaises(ValueError):
            parent.to_html()

    def test_parent_props_with_children(self):
        child1 = LeafNode(None, "Click")
        child2 = LeafNode("b", "Here")
        parent = ParentNode("a", [child1, child2], {"href": "https://boot.dev"})
        self.assertEqual(
            parent.to_html(),
            '<a href="https://boot.dev">Click<b>Here</b></a>'
        )

    def test_parent_with_children_props(self):
        child1 = LeafNode(None, "Click")
        child2 = LeafNode("a", "Here", {"href": "https://boot.dev"})
        parent = ParentNode("b", [child1, child2])
        self.assertEqual(
            parent.to_html(),
            '<b>Click<a href="https://boot.dev">Here</a></b>'
        )


if __name__ == "__main__":
    unittest.main()

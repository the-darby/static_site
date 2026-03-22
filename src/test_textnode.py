import unittest

from textnode import TextNode, TextType, text_node_to_html_node


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_not_eq(self):
        node = TextNode("This is a text node", TextType.TEXT)
        node2 = TextNode("This is a text node", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_not_eq_links(self):    
        node = TextNode("This is a text node", TextType.LINK, "https://boot.dev")
        node2 = TextNode("This is a text node", TextType.IMAGE, "https://boot.dev")
        self.assertNotEqual(node, node2)

    def test_url_none(self):
        node = TextNode("This is a text node", TextType.LINK)
        node2 = TextNode("This is a text node", TextType.LINK, "https://boot.dev")
        self.assertNotEqual(node, node2)

    def test_text_to_html_node(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_invalid_to_html_node(self):
        invalid_node = TextNode("This is not a text node", TextType.TEXT)
        invalid_node.text_type = "invalid"
        with self.assertRaises(ValueError):
            text_node_to_html_node(invalid_node)

    def test_text_bold_to_html_node(self):
        node = TextNode("This is a text node", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(
                html_node.to_html(),
                "<b>This is a text node</b>"
                )

    def test_text_to_html_node_link(self):
        node = TextNode("Click Me!", TextType.LINK, "https://boot.dev")
        html_node = text_node_to_html_node(node)
        self.assertEqual(
                html_node.to_html(),
                '<a href="https://boot.dev">Click Me!</a>'
                )

    def test_text_to_html_node_image(self):
        node = TextNode("A picture of some image", TextType.IMAGE, "https://someimage.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(
                html_node.to_html(),
                '<img src="https://someimage.com" alt="A picture of some image"></img>'
                )



if __name__ == "__main__":
    unittest.main()

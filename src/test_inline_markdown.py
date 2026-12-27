import unittest

from inline_markdown import (
    extract_markdown_images,
    extract_markdown_links,
    split_nodes_delimiter,
    split_nodes_image,
    split_nodes_link,
    text_to_textnodes,
)
from textnode import TextNode, TextType


class TestInlineMarkdown(unittest.TestCase):

    def test_bold(self):
        node = TextNode("Hello **world**", TextType.TEXT)

        self.assertEqual(
            split_nodes_delimiter([node], "**", TextType.BOLD),
            [
                TextNode("Hello ", TextType.TEXT),
                TextNode("world", TextType.BOLD),
            ],
        )

    def test_italic(self):
        node = TextNode("Hello _world_", TextType.TEXT)

        self.assertEqual(
            split_nodes_delimiter([node], "_", TextType.ITALIC),
            [
                TextNode("Hello ", TextType.TEXT),
                TextNode("world", TextType.ITALIC),
            ],
        )

    def test_code(self):
        node = TextNode("Use `print()`", TextType.TEXT)

        self.assertEqual(
            split_nodes_delimiter([node], "`", TextType.CODE),
            [
                TextNode("Use ", TextType.TEXT),
                TextNode("print()", TextType.CODE),
            ],
        )

    def test_invalid_markdown(self):
        node = TextNode("Hello **world", TextType.TEXT)

        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "**", TextType.BOLD)

    def test_extract_images(self):
        text = "Look at ![cat](cat.png)"
        self.assertEqual(
            extract_markdown_images(text),
            [("cat", "cat.png")]
        )

    def test_extract_links(self):
        text = "Visit [Google](https://google.com)"
        self.assertEqual(
            extract_markdown_links(text),
            [("Google", "https://google.com")]
        )

    def test_ignore_images(self):
        text = "Look at ![cat](cat.png)"
        self.assertEqual(extract_markdown_links(text), [])

    def test_no_matches(self):
        text = "Hello world"
        self.assertEqual(extract_markdown_images(text), [])
        self.assertEqual(extract_markdown_links(text), [])

    def test_split_links(self):
        node = TextNode("Visit [Google](google.com) today", TextType.TEXT)

        self.assertEqual(
            split_nodes_link([node]),
            [
                TextNode("Visit ", TextType.TEXT),
                TextNode("Google", TextType.LINK, "google.com"),
                TextNode(" today", TextType.TEXT),
            ],
        )

    def test_split_images(self):
        node = TextNode("Look at ![cat](cat.png)", TextType.TEXT)

        self.assertEqual(
            split_nodes_image([node]),
            [
                TextNode("Look at ", TextType.TEXT),
                TextNode("cat", TextType.IMAGE, "cat.png"),
            ],
        )

    def test_no_links(self):
        node = TextNode("Hello world", TextType.TEXT)
        self.assertEqual(split_nodes_link([node]), [node])

    def test_preserve_bold(self):
        node = TextNode("Hello world", TextType.BOLD)
        self.assertEqual(split_nodes_link([node]), [node])

    def test_multiple_links(self):
        node = TextNode("[A](a.com)[B](b.com)", TextType.TEXT)

        self.assertEqual(
            split_nodes_link([node]),
            [
                TextNode("A", TextType.LINK, "a.com"),
                TextNode("B", TextType.LINK, "b.com"),
            ],
        )


    def test_text_to_textnodes(self):
        text = "I love **pizza** and _pasta_."

        self.assertEqual(
            text_to_textnodes(text),
            [
                TextNode("I love ", TextType.TEXT),
                TextNode("pizza", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("pasta", TextType.ITALIC),
                TextNode(".", TextType.TEXT),
            ],
        )

    def test_plain_text(self):
        self.assertEqual(
            text_to_textnodes("Hello world"),
            [TextNode("Hello world", TextType.TEXT)],
        )

    def test_all_types(self):
        text = "**Bold** _Italic_ `code` ![Cat](cat.png) [Google](google.com)"

        self.assertEqual(
            text_to_textnodes(text),
            [
                TextNode("Bold", TextType.BOLD),
                TextNode(" ", TextType.TEXT),
                TextNode("Italic", TextType.ITALIC),
                TextNode(" ", TextType.TEXT),
                TextNode("code", TextType.CODE),
                TextNode(" ", TextType.TEXT),
                TextNode("Cat", TextType.IMAGE, "cat.png"),
                TextNode(" ", TextType.TEXT),
                TextNode("Google", TextType.LINK, "google.com"),
            ],
        )

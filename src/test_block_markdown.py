import unittest

from block_markdown import (
    BlockType,
    block_to_block_type,
    markdown_to_blocks,
    markdown_to_html_node,
)


class TestBlockMarkdown(unittest.TestCase):

    def test_multiple_blocks(self):
        md = "# Heading\n\nParagraph\n\n- Pizza\n- Pasta"

        self.assertEqual(
            markdown_to_blocks(md),
            [
                "# Heading",
                "Paragraph",
                "- Pizza\n- Pasta",
            ],
        )

    def test_extra_newlines(self):
        md = "Hello\n\n\n\nWorld"

        self.assertEqual(
            markdown_to_blocks(md),
            ["Hello", "World"],
        )

    def test_whitespace(self):
        md = "  Hello  \n\n  World  "

        self.assertEqual(
            markdown_to_blocks(md),
            ["Hello", "World"],
        )

    def test_empty_document(self):
        self.assertEqual(markdown_to_blocks(""), [])

    def test_single_block(self):
        self.assertEqual(
            markdown_to_blocks("Hello\nWorld"),
            ["Hello\nWorld"],
        )

    def test_heading(self):
        self.assertEqual(
            block_to_block_type("## Hello"),
            BlockType.HEADING,
        )
    
    def test_paragraph(self):
        self.assertEqual(
            block_to_block_type("Hello world"),
            BlockType.PARAGRAPH,
        )
    
    def test_code(self):
        self.assertEqual(
            block_to_block_type("```\nprint('Hello')\n```"),
            BlockType.CODE,
        )
    
    def test_quote(self):
        self.assertEqual(
            block_to_block_type("> Hello\n> World"),
            BlockType.QUOTE,
        )
    
    def test_unordered_list(self):
        self.assertEqual(
            block_to_block_type("- Pizza\n- Pasta"),
            BlockType.UNORDERED_LIST,
        )
    
    def test_ordered_list(self):
        self.assertEqual(
            block_to_block_type("1. Pizza\n2. Pasta"),
            BlockType.ORDERED_LIST,
        )
    
    def test_invalid_ordered_list(self):
        self.assertEqual(
            block_to_block_type("1. Pizza\n3. Pasta"),
            BlockType.PARAGRAPH,
        )
    
    def test_invalid_heading(self):
        self.assertEqual(
            block_to_block_type("####### Hello"),
            BlockType.PARAGRAPH,
        )

    def test_paragraphs(self):
        md = "I love **pizza**.\n\nI love _pasta_."

        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><p>I love <b>pizza</b>.</p>"
            "<p>I love <i>pasta</i>.</p></div>",
        )

    def test_heading(self):
        self.assertEqual(
            markdown_to_html_node("# Hello").to_html(),
            "<div><h1>Hello</h1></div>",
        )

    def test_unordered_list(self):
        self.assertEqual(
            markdown_to_html_node("- Pizza\n- Pasta").to_html(),
            "<div><ul><li>Pizza</li><li>Pasta</li></ul></div>",
        )

    def test_ordered_list(self):
        self.assertEqual(
            markdown_to_html_node("1. Pizza\n2. Pasta").to_html(),
            "<div><ol><li>Pizza</li><li>Pasta</li></ol></div>",
        )

    def test_quote(self):
        self.assertEqual(
            markdown_to_html_node("> Hello").to_html(),
            "<div><blockquote>Hello</blockquote></div>",
        )

    def test_codeblock(self):
        md = "```\nThis is **not bold**\n```"

        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><pre><code>This is **not bold**\n</code></pre></div>",
        )



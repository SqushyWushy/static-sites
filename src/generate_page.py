import os

from block_markdown import markdown_to_html_node


def extract_title(markdown):
    for line in markdown.split("\n"):
        if line.startswith("# "):
            return line[2:].strip()

    raise ValueError("No h1 heading found")


def generate_page(
    from_path, template_path, dest_path, basepath="/"
):
    print(
        f"Generating page from {from_path} "
        f"to {dest_path} using {template_path}"
    )

    with open(from_path, "r") as file:
        markdown = file.read()

    with open(template_path, "r") as file:
        template = file.read()

    html = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)

    page = template.replace("{{ Title }}", title)
    page = page.replace("{{ Content }}", html)

    page = page.replace('href="/', f'href="{basepath}')
    page = page.replace('src="/', f'src="{basepath}')

    directory = os.path.dirname(dest_path)

    if directory:
        os.makedirs(directory, exist_ok=True)

    with open(dest_path, "w") as file:
        file.write(page)


def generate_pages_recursive(
    dir_path_content, template_path, dest_dir_path,
    basepath="/"
):
    for entry in os.listdir(dir_path_content):
        source_path = os.path.join(dir_path_content, entry)
        dest_path = os.path.join(dest_dir_path, entry)

        if os.path.isdir(source_path):
            generate_pages_recursive(
                source_path,
                template_path,
                dest_path,
                basepath
            )

        elif entry.endswith(".md"):
            dest_path = os.path.splitext(dest_path)[0] + ".html"

            generate_page(
                source_path,
                template_path,
                dest_path,
                basepath
            )

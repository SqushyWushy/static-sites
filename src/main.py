import os
import shutil
import sys

from generate_page import generate_pages_recursive


def copy_directory(source, destination):
    if not os.path.exists(destination):
        os.mkdir(destination)

    for item in os.listdir(source):
        source_path = os.path.join(source, item)
        destination_path = os.path.join(destination, item)

        if os.path.isfile(source_path):
            print(f"Copying {source_path} to {destination_path}")
            shutil.copy(source_path, destination_path)
        else:
            copy_directory(source_path, destination_path)


def main():
    basepath = "/"

    if len(sys.argv) > 1:
        basepath = sys.argv[1]

    source = "static"
    destination = "docs"

    if os.path.exists(destination):
        shutil.rmtree(destination)

    copy_directory(source, destination)

    generate_pages_recursive(
        "content",
        "template.html",
        destination,
        basepath
    )


if __name__ == "__main__":
    main()

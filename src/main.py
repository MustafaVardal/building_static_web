from textnode import TextNode
import os
import shutil
from generatepage import generate_page, generate_pages_recursive


def copy_source_to_destination(source, destination):
    if os.path.exists(destination):
        shutil.rmtree(destination)

    os.mkdir(destination)

    # shutil.copytree(source, destination)
    for dirx in os.listdir(source):
        from_path = os.path.join(source, dirx)
        dest_path = os.path.join(destination, dirx)
        if os.path.isfile(from_path):
            shutil.copy(from_path, dest_path)
            print(f"* {from_path} -> {dest_path}")
        else:
            copy_source_to_destination(from_path, dest_path)


def main():
    #    text = "This is some anchor text"
    #    link = "link"
    #    url = "https://www.boot.dev"
    #    text_node = TextNode(text, link, url)
    #    print(text_node.__repr__())

    copy_source_to_destination('static', 'public')
    generate_pages_recursive('content', 'template.html', 'public')


if __name__ == "__main__":
    main()

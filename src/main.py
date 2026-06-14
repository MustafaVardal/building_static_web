import os
import shutil
import sys
from generatepage import generate_pages_recursive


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
    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]

    copy_source_to_destination('static', 'public')
    generate_pages_recursive('content', 'template.html', 'public', basepath)


if __name__ == "__main__":
    main()

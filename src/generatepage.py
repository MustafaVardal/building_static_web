import os
from markdown_blocks import markdown_to_html_node
from extracttitle import extract_title


def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    path_content = ""
    template_content = ""
    if os.path.exists(from_path):
        with open(from_path, 'r') as files:
            path_content = files.read()
    else:
        raise FileNotFoundError("File Not Found")

    if os.path.exists(template_path):
        with open(template_path, 'r') as files:
            template_content = files.read()
    else:
        raise FileNotFoundError("File Not Found")
    node = markdown_to_html_node(path_content)
    html_string = node.to_html()
    title = extract_title(path_content)
    template_content = template_content.replace("{{ Title }}", title).replace("{{ Content }}", html_string)
    template_content = template_content.replace('href="/', 'href="' + basepath)
    template_content = template_content.replace('src="/', 'src="' + basepath)
    dirf = os.path.dirname(dest_path)
    os.makedirs(dirf, exist_ok=True)

    with open(dest_path, 'w') as files:
        files.write(template_content)


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    os.makedirs(dest_dir_path, exist_ok=True)

    for entry in os.listdir(dir_path_content):
        source_path = os.path.join(dir_path_content, entry)
        dest_path = os.path.join(dest_dir_path, entry)

        if os.path.isfile(source_path):
            if entry.endswith(".md"):
                html_name = entry.replace(".md", ".html")
                final_dest = os.path.join(dest_dir_path, html_name)
                generate_page(source_path, template_path, final_dest, basepath)
        else:
            generate_pages_recursive(source_path, template_path, dest_path, basepath)

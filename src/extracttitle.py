def extract_title(markdown):

    lines = markdown.split('\n')
    for line in lines:
        if line.startswith('# '):
            title = line[2:].strip()
            if title:
                return title

    else:
        raise ValueError("No header.")

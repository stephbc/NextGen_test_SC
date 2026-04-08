# Download and use this file for the coding exercise.

# Write a program to parse and extract: 
# - All unique authors (by name + Facebook ID combination)
# - Page numbers where each author appears (sorted) 

# Output Format
#     Author: Sarah Johnson (Facebook: 202020202020202)   Pages: 1, 3, 5, 7, 12, 45, ... 
#     Author: أحمد السالم (Facebook: 101010101010101)   Pages: 2, 4, 8, 9, 15, ... 

# Submission Guidelines
# - Share code in a GitHub repo or as a zip file
# - Include a short README with setup and run instructions
# - Submit within 2 hours of starting

# Do not use AI, help or other coding related tools.

###

import re
from collections import defaultdict
from lxml import etree
from bs4 import BeautifulSoup

def parse_huge_file():
    # Dict where key is author info and value is set of page nums
    authors = defaultdict(set)

    # Regex for author name and ID
    author_regex = re.compile(r"^(.*?)\s*\(Facebook[:\s]+(\d+)\)", re.UNICODE | re.IGNORECASE)

    # Regex for page numbers
    page_regex = re.compile(r"Page Numbers (\d+)")

    # Iterparse to stream file
    context = etree.iterparse(
        "huge_chat_export.html",
        html=True,
        events=("start", "end"),
        tag="div"
    )

    for _event, element in context:
        chunk = etree.tostring(element, encoding="unicode")
        soup = BeautifulSoup(chunk, "lxml")

        # Extract page number
        page_num = None
        page_match = page_regex.search(soup.get_text())
        if page_match:
            page_num = int(page_match.group(1))

        # Extract author
        div_text = soup.get_text(strip=True)
        author_match = author_regex.search(div_text)

        if author_match and page_num is not None:
            name = author_match.group(1).strip()
            fb_id = author_match.group(2).strip()
            authors[(name, fb_id)].add(page_num)

        # always clear after
        element.clear()

    return authors

authors_d = parse_huge_file()

for (name, id), pages in authors_d.items():
    print(f"Author: {name} (Facebook: {id})   Pages: {", ".join(sorted(pages))}")

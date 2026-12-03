"""qhistory web RSS feed module"""

from typing import List

from qhistory.statistics.record import Record


def rss_create(records: List[Record], title: str, site_url: str) -> str:
    """_summary_

    Args:
        records (List[Record]): _description_
        title (str): _description_
        site_url (str): _description_

    Returns:
        str: _description_
    """

    lines = []

    lines.append('<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">')
    lines.append("<channel>")
    lines.append(
        f'<atom:link href="{site_url.rstrip("/")+"/rss.xml"}" rel="self" type="application/rss+xml"/>'
    )
    lines.append(f"<title>{title}</title>")
    lines.append(f"<link>{site_url}</link>")
    lines.append("<language>en-US</language>")
    lines.append("<description>Quake 1 games history</description>")

    for record in records:
        lines.append(record.xml())

    lines.append("</channel>")
    lines.append("</rss>")

    ans = "\n".join(lines)

    return ans

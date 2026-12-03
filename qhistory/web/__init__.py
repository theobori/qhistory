"""web module"""

from qhistory.web.homepage import homepage_html_render
from qhistory.web.favicon import favicon_base64_write
from qhistory.web.font import font_base64_write
from qhistory.web.rss import rss_create

__all__ = [
    "homepage_html_render",
    "favicon_base64_write",
    "font_base64_write",
    "rss_create",
]

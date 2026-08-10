"""
extensions/wrappers.py — HTML 响应式包裹组件 (Table, Video)
"""

import re
from markdown.extensions import Extension
from markdown.postprocessors import Postprocessor


class ResponsiveWrappersPostprocessor(Postprocessor):
    """自动给 table 和 video 嵌套响应式包裹层"""

    TABLE_RE = re.compile(r'(<table>.*?</table>)', re.DOTALL)
    VIDEO_RE = re.compile(r'(<iframe[^>]+(?:youtube|bilibili)[^>]*></iframe>)')

    def run(self, text):
        text = self.TABLE_RE.sub(r'<div class="table-wrapper">\1</div>', text)
        text = self.VIDEO_RE.sub(r'<div class="video-wrapper">\1</div>', text)
        return text


class ResponsiveWrappersExtension(Extension):
    def extendMarkdown(self, md):
        md.postprocessors.register(
            ResponsiveWrappersPostprocessor(md),
            'responsive_wrappers',
            20
        )

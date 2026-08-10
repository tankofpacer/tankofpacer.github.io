"""
extensions/inline_styles.py — 自定义内联格式扩展

用法：在 Markdown 中使用以下语法：

```markdown
==高亮文本==              → <mark>高亮文本</mark>
~~删除线~~                → <del>删除线</del>（GitHub 风格，标准支持）
!!警告文本!!              → <span class="text-alert">警告文本</span>
`行内代码`                → <code>行内代码</code>（标准支持）
```

新增支持：
- ==高亮== → <mark>高亮</mark>
- !!警告!! → <span class="text-alert">警告</span>
- ^^上标^^ → <sup>上标</sup>
- ,,下标,, → <sub>下标</sub>
"""

import re
from markdown.extensions import Extension
from markdown.inlinepatterns import InlineProcessor
import xml.etree.ElementTree as etree


class HighlightInlineProcessor(InlineProcessor):
    """==高亮文本== → <mark>高亮文本</mark>"""
    def handleMatch(self, m, data):
        el = etree.Element('mark')
        el.text = m.group(1)
        return el, m.start(0), m.end(0)


class AlertInlineProcessor(InlineProcessor):
    """!!警告文本!! → <span class="text-alert">警告文本</span>"""
    def handleMatch(self, m, data):
        el = etree.Element('span')
        el.set('class', 'text-alert')
        el.text = m.group(1)
        return el, m.start(0), m.end(0)


class SuperscriptInlineProcessor(InlineProcessor):
    """^^上标^^ → <sup>上标</sup>"""
    def handleMatch(self, m, data):
        el = etree.Element('sup')
        el.text = m.group(1)
        return el, m.start(0), m.end(0)


class SubscriptInlineProcessor(InlineProcessor):
    """,,下标,, → <sub>下标</sub>"""
    def handleMatch(self, m, data):
        el = etree.Element('sub')
        el.text = m.group(1)
        return el, m.start(0), m.end(0)


class StrikethroughInlineProcessor(InlineProcessor):
    """~~删除线~~ → <del>删除线</del>"""
    def handleMatch(self, m, data):
        el = etree.Element('del')
        el.text = m.group(1)
        return el, m.start(0), m.end(0)


class InlineStylesExtension(Extension):
    """Markdown 扩展：自定义内联格式"""

    def extendMarkdown(self, md):
        md.registerExtension(self)

        # 注册内联处理器
        # 优先级数字越小越先处理（在标准格式之后）

        # ==高亮==
        md.inlinePatterns.register(
            HighlightInlineProcessor(r'==(.+?)==', md),
            'highlight',
            195  # 在标准 emphasis 之后
        )

        # ~~删除线~~
        md.inlinePatterns.register(
            StrikethroughInlineProcessor(r'~~(.+?)~~', md),
            'strikethrough',
            196
        )

        # !!警告!!
        md.inlinePatterns.register(
            AlertInlineProcessor(r'!!(.+?)!!', md),
            'alert',
            194
        )

        # ^^上标^^
        md.inlinePatterns.register(
            SuperscriptInlineProcessor(r'\^\^(.+?)\^\^', md),
            'superscript',
            193
        )

        # ,,下标,,
        md.inlinePatterns.register(
            SubscriptInlineProcessor(r',,(.+?),,', md),
            'subscript',
            192
        )


def makeExtension(**kwargs):
    return InlineStylesExtension(**kwargs)

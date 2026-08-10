"""
extensions/callout.py — 自定义卡片块扩展

用法：在 Markdown 中使用以下语法：

```markdown
::: info
这是提示信息的内容。
可以有多行。
:::

::: warning
这是警告信息的内容。
:::

::: tip
这是技巧/建议的内容。
:::
```

渲染为：
<div class="callout callout--info">
    <div class="callout__icon">ℹ️</div>
    <div class="callout__content">...</div>
</div>
"""

import re
import xml.etree.ElementTree as etree
from markdown.extensions import Extension
from markdown.blockprocessors import BlockProcessor


class CalloutExtension(Extension):
    """Markdown 扩展：支持 ::: info / warning / tip / danger / note 卡片块"""

    def extendMarkdown(self, md):
        md.registerExtension(self)
        md.parser.blockprocessors.register(
            CalloutBlockProcessor(md.parser),
            'callout',
            80  # 在标准段落块处理之前
        )


class CalloutBlockProcessor(BlockProcessor):
    """块处理器：:::type...::: 语法"""

    # 匹配 ::: type 开头（支持 tips 或 tip，支持3个及以上冒号，捕获标题文本）
    CALLOUT_START_RE = re.compile(
        r'^:{3,}\s*(info|warning|tips?|danger|note)\b\s*(.*)$',
        re.IGNORECASE
    )

    CALLOUT_END_RE = re.compile(r'^:{3,}\s*$')

    CALLOUT_MAP = {
        'info':    {'icon': 'ℹ️', 'class': 'callout--info'},
        'warning': {'icon': '⚠️', 'class': 'callout--warning'},
        'tips':    {'icon': '💡', 'class': 'callout--tips'},
        'tip':     {'icon': '💡', 'class': 'callout--tips'},
        'danger':  {'icon': '🚫', 'class': 'callout--danger'},
        'note':    {'icon': '📝', 'class': 'callout--note'},
    }

    def test(self, parent, block):
        """判断当前块第一行是否是 callout 起始行"""
        first_line = block.split('\n', 1)[0].strip()
        return bool(self.CALLOUT_START_RE.match(first_line))

    def run(self, parent, blocks):
        """处理 callout 块"""
        # 获取起始块（可能是包含整个 callout 的单个块）
        block = blocks.pop(0)
        lines = block.split('\n')

        # 第一行必须是 ::: type，捕获标题文本（如 💡 综合建议）
        match = self.CALLOUT_START_RE.match(lines[0])
        if not match:
            # 不符合预期，放回并跳过
            blocks.insert(0, block)
            return
        callout_type = match.group(1).lower()
        title_text = match.group(2).strip() if match.group(2) else ''

        # tips 和 tip 统一为 tips
        if callout_type == 'tip':
            callout_type = 'tips'

        config = self.CALLOUT_MAP.get(callout_type, self.CALLOUT_MAP['note'])

        # 在剩余行中查找结束标记 :::
        content_lines = []
        end_index = -1
        for i in range(1, len(lines)):
            if self.CALLOUT_END_RE.match(lines[i]):
                end_index = i
                break
            content_lines.append(lines[i])

        # 如果第一行有标题文本，加到内容最前面
        if title_text:
            content_lines.insert(0, f'**{title_text}**')

        # 如果找到了结束标记，结束标记之后的行需要放回 blocks 开头
        if end_index != -1 and end_index + 1 < len(lines):
            remaining = '\n'.join(lines[end_index + 1:])
            if remaining.strip():
                blocks.insert(0, remaining)

        # 创建 callout HTML 结构
        div = etree.SubElement(parent, 'div')
        div.set('class', f'callout {config["class"]}')

        icon = etree.SubElement(div, 'div')
        icon.set('class', 'callout__icon')
        icon.text = config['icon']

        content_div = etree.SubElement(div, 'div')
        content_div.set('class', 'callout__content')

        # 递归解析 callout 内容中的 Markdown
        if content_lines:
            content_block = '\n'.join(content_lines)
            self.parser.parseBlocks(content_div, [content_block])


def makeExtension(**kwargs):
    return CalloutExtension(**kwargs)

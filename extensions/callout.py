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
        """处理跨多行的 callout 块，直到显式遇到结束标记 ::: 为止。"""
        block = blocks.pop(0)
        lines = block.split('\n')

        # 第一行必须是 ::: type，捕获标题文本（如 💡 综合建议）
        match = self.CALLOUT_START_RE.match(lines[0])
        if not match:
            blocks.insert(0, block)
            return

        callout_type = match.group(1).lower()
        title_text = match.group(2).strip() if match.group(2) else ''

        # tips 和 tip 统一为 tips
        if callout_type == 'tip':
            callout_type = 'tips'

        config = self.CALLOUT_MAP.get(callout_type, self.CALLOUT_MAP['note'])

        content_lines = []
        end_found = False
        remaining_after_end = []

        # 处理第一个 block 中起始行之后的内容
        first_end_index = -1
        for i, line in enumerate(lines[1:], start=1):
            if self.CALLOUT_END_RE.match(line):
                first_end_index = i
                end_found = True
                break
            content_lines.append(line)

        # 如果结束标记在第一个 block 中，结束标记之后的行需要放回 blocks
        if first_end_index != -1 and first_end_index + 1 < len(lines):
            remaining_after_end = lines[first_end_index + 1:]

        # 如果第一个 block 未找到结束标记，继续消费后续 blocks
        while not end_found and blocks:
            next_block = blocks.pop(0)
            next_lines = next_block.split('\n')

            # 如果下一个 block 的第一行就是结束标记，不要在内容末尾额外添加空行
            if not self.CALLOUT_END_RE.match(next_lines[0]):
                # 恢复原始的空行分隔，使后续 block 成为新的段落
                if content_lines and content_lines[-1] != '':
                    content_lines.append('')

            end_index_in_block = -1
            for i, line in enumerate(next_lines):
                if self.CALLOUT_END_RE.match(line):
                    end_index_in_block = i
                    end_found = True
                    break

            if end_index_in_block != -1:
                content_lines.extend(next_lines[:end_index_in_block])
                if end_index_in_block + 1 < len(next_lines):
                    remaining_after_end = next_lines[end_index_in_block + 1:]
            else:
                content_lines.extend(next_lines)

        # 如果第一行有标题文本，加到内容最前面
        if title_text:
            content_lines.insert(0, f'**{title_text}**')

        # 如果结束标记之后还有剩余内容，放回 blocks 开头继续解析
        if remaining_after_end:
            remaining = '\n'.join(remaining_after_end)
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

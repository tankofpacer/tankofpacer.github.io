"""
extensions/tab_group.py — Tab 分组组件后处理器
"""

import re
from markdown.extensions import Extension
from markdown.postprocessors import Postprocessor


class TabGroupPostprocessor(Postprocessor):
    """在 Markdown 转换为 HTML 后，解析 Tab 标记并调用 Jinja2 渲染模板"""

    TAB_MARKER = re.compile(r'<!--\s*tab:\s*([^\n]+?)\s*-->')
    GROUP_PATTERN = re.compile(
        r'<!--\s*tab-group-start\s*-->(.*?)<!--\s*tab-group-end\s*-->',
        re.DOTALL
    )

    def __init__(self, md, jinja_env=None):
        super().__init__(md)
        self.jinja_env = jinja_env

    def run(self, text):
        def _replace(match):
            inner = match.group(1)
            tabs = []
            tab_id = 0
            current_label = None
            current_lines = []

            for line in inner.split('\n'):
                m = self.TAB_MARKER.match(line.strip())
                if m:
                    if current_label is not None:
                        content = '\n'.join(current_lines).strip()
                        if content:
                            tabs.append({
                                'id': f'tab-{tab_id}',
                                'label': current_label,
                                'content': content
                            })
                            tab_id += 1
                    current_label = m.group(1).strip()
                    current_lines = []
                else:
                    current_lines.append(line)

            if current_label is not None:
                content = '\n'.join(current_lines).strip()
                if content:
                    tabs.append({
                        'id': f'tab-{tab_id}',
                        'label': current_label,
                        'content': content
                    })

            if not tabs:
                return match.group(0)

            if self.jinja_env:
                try:
                    template = self.jinja_env.get_template('partials/tab-group.html')
                    return template.render(tabs=tabs)
                except Exception as e:
                    print(f"  ⚠ Tab 模板渲染失败: {e}")
            return match.group(0)

        return self.GROUP_PATTERN.sub(_replace, text)


class TabGroupExtension(Extension):
    def __init__(self, jinja_env=None, **kwargs):
        super().__init__(**kwargs)
        self.jinja_env = jinja_env

    def extendMarkdown(self, md):
        md.postprocessors.register(
            TabGroupPostprocessor(md, jinja_env=self.jinja_env),
            'tab_group',
            25
        )

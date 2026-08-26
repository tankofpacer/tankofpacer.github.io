"""
extensions/inline_styles.py — 自定义内联格式扩展

用法：在 Markdown 中使用以下语法：

```markdown
==高亮文本==              → <mark>高亮文本</mark>
~~删除线~~                → <del>删除线</del>（GitHub 风格，标准支持）
!!警告文本!!              → <span class="text-alert">警告文本</span>
`行内代码`                → <code>行内代码</code>（标准支持）

新增支持：
- ==高亮== → <mark>高亮</mark>
- !!警告!! → <span class="text-alert">警告</span>
- ^^上标^^ → <sup>上标</sup>
- ,,下标,, → <sub>下标</sub>
%{option}正文% → <span style="...">正文</span> 或 <span class="style-preset-...">正文</span>
示例：
%{orange}橙色文字%        → <span style="color: #F9801D;">橙色文字</span>
%{Legendary}传奇装备%     → <span class="style-preset-Legendary" style="...">传奇装备</span>
%{Mythic s:24px}神话%     → <span class="style-preset-Mythic" style="...">神话</span>
```
"""

import re
from markdown.extensions import Extension
from markdown.inlinepatterns import InlineProcessor
import xml.etree.ElementTree as etree


# ========== 现有处理器（不变）==========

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


# ========== %{option}正文% 自定义样式处理器 ==========

class CustomStyleInlineProcessor(InlineProcessor):
    """%{选项}正文% → 带样式/预设的 <span>

    处理优先级：
    1. 组合保留词（text_style_presets）
    2. 常用色标签（common_colors）
    3. 前缀显式解析（c:/color=, s:/size=, f:/font=）
    4. 特征识别与无前缀退化（带单位数字→字号，6位16进制→颜色）
    """

    # 匹配 %{...}...%
    RE = re.compile(r'%\{(.+?)\}(.+?)%')

    # 字号单位正则
    SIZE_RE = re.compile(r'^[\d.]+(px|rem|em|%|pt)$', re.IGNORECASE)
    # 6位16进制颜色（带或不带#）
    HEX_COLOR_RE = re.compile(r'^#?[0-9a-fA-F]{6}$')
    # 显式前缀
    EXPLICIT_RE = re.compile(
        r'^(?:c:|color=)(.+)$|'
        r'^(?:s:|size=)(.+)$|'
        r'^(?:f:|font=)(.+)$',
        re.IGNORECASE
    )

    def __init__(self, md, site_config=None):
        # InlineProcessor 需要 pattern 和 md
        super().__init__(self.RE.pattern, md)
        self.site_config = site_config or {}
        self._load_configs()

    def _load_configs(self):
        """从 site_config 加载色表与预设词表"""
        self.common_colors = self.site_config.get('common_colors', {})
        self.text_style_presets = self.site_config.get('text_style_presets', {})

        # 建立大小写不敏感、下划线/空格转换的颜色查找表
        self.color_lookup = {}
        for key, val in self.common_colors.items():
            # 原始 key
            self.color_lookup[key.lower()] = val
            # 下划线替换为空格
            self.color_lookup[key.lower().replace('_', ' ')] = val
            # 空格替换为下划线
            self.color_lookup[key.lower().replace(' ', '_')] = val

        # 预设词表大小写不敏感查找
        self.preset_lookup = {}
        for key, val in self.text_style_presets.items():
            self.preset_lookup[key.lower()] = (key, val)

    def _normalize_token(self, token):
        """标准化 token：去除首尾空白，统一小写"""
        return token.strip().lower()

    def _parse_options(self, options_str):
        """解析选项字符串，返回 (preset_name, preset_config, style_dict, class_name)

        preset_name: 保留词名称（若无则为 None）
        preset_config: 保留词配置字典
        style_dict: 最终合并的 style 属性字典
        class_name: CSS 类名（若有保留词）
        """
        # 按空格或逗号分割参数
        tokens = re.split(r'[\s,]+', options_str)
        tokens = [t for t in tokens if t.strip()]

        preset_name = None
        preset_config = None
        class_name = None
        style = {}

        # 检查第一个 token 是否是保留词
        if tokens:
            first_norm = self._normalize_token(tokens[0])
            if first_norm in self.preset_lookup:
                preset_name, preset_config = self.preset_lookup[first_norm]
                class_name = f"style-preset-{preset_name}"
                # 装载预设样式
                if preset_config:
                    if 'color' in preset_config:
                        style['color'] = preset_config['color']
                    if 'font' in preset_config:
                        style['font-family'] = preset_config['font']
                    if 'size' in preset_config:
                        style['font-size'] = preset_config['size']
                # 后续参数从第二个开始处理
                tokens = tokens[1:]

        # 处理剩余参数
        for token in tokens:
            token_stripped = token.strip()
            if not token_stripped:
                continue

            # 1. 先尝试显式前缀解析
            m = self.EXPLICIT_RE.match(token_stripped)
            if m:
                color_val = m.group(1)
                size_val = m.group(2)
                font_val = m.group(3)
                if color_val is not None:
                    style['color'] = self._resolve_color(color_val.strip())
                elif size_val is not None:
                    style['font-size'] = size_val.strip()
                elif font_val is not None:
                    style['font-family'] = font_val.strip()
                continue

            # 2. 尝试常用色标签
            color_val = self._resolve_color(token_stripped)
            if color_val:
                style['color'] = color_val
                continue

            # 3. 特征识别
            if self.SIZE_RE.match(token_stripped):
                style['font-size'] = token_stripped
                continue
            if self.HEX_COLOR_RE.match(token_stripped):
                style['color'] = token_stripped if token_stripped.startswith('#') else f"#{token_stripped}"
                continue

            # 4. 无前缀退化匹配：颜色 -> 字号 -> 字体
            # 先尝试作为颜色（可能是其他格式如 #rgb 或 named color）
            # 这里我们已经尝试了 common_colors 和 hex，剩下的默认识别为字体
            if 'font-family' not in style:
                style['font-family'] = token_stripped
            elif 'font-size' not in style:
                style['font-size'] = token_stripped
            elif 'color' not in style:
                style['color'] = token_stripped

        return preset_name, preset_config, style, class_name

    def _resolve_color(self, token):
        """解析颜色 token，返回 hex 值或 None"""
        norm = self._normalize_token(token)
        # 检查 common_colors
        if norm in self.color_lookup:
            return self.color_lookup[norm]
        # 检查 6位16进制
        if self.HEX_COLOR_RE.match(token):
            return token if token.startswith('#') else f"#{token}"
        return None

    def handleMatch(self, m, data):
        options_str = m.group(1)
        text = m.group(2)

        _, _, style, class_name = self._parse_options(options_str)

        el = etree.Element('span')
        if class_name:
            el.set('class', class_name)
        if style:
            style_str = '; '.join(f"{k}: {v}" for k, v in style.items())
            el.set('style', style_str)
        el.text = text

        return el, m.start(0), m.end(0)


# ========== 扩展入口 ==========

class InlineStylesExtension(Extension):
    """Markdown 扩展：自定义内联格式"""

    def __init__(self, site_config=None, **kwargs):
        self.site_config = site_config or {}
        super().__init__(**kwargs)

    def extendMarkdown(self, md):
        md.registerExtension(self)

        # ==高亮==
        md.inlinePatterns.register(
            HighlightInlineProcessor(r'==(.+?)==', md),
            'highlight',
            195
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

        # %{option}正文%
        md.inlinePatterns.register(
            CustomStyleInlineProcessor(md, site_config=self.site_config),
            'custom_style',
            191
        )


def makeExtension(**kwargs):
    return InlineStylesExtension(**kwargs)

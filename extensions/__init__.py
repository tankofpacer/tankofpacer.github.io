"""
extensions/__init__.py — 统一站点自定义 Markdown 扩展入口
"""

from .callout import CalloutExtension
from .inline_styles import InlineStylesExtension
from .tab_group import TabGroupExtension
from .wrappers import ResponsiveWrappersExtension


def get_site_extensions(jinja_env=None, site_config=None):
    """返回全站所有自定义扩展实例列表"""
    return [
        CalloutExtension(),
        InlineStylesExtension(site_config=site_config),
        TabGroupExtension(jinja_env=jinja_env),
        ResponsiveWrappersExtension(),
    ]
    """返回全站所有自定义扩展实例列表"""
    return [
        CalloutExtension(),
        InlineStylesExtension(),
        TabGroupExtension(jinja_env=jinja_env),
        ResponsiveWrappersExtension(),
    ]

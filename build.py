#!/usr/bin/env python3
"""
build.py — Markdown → HTML 站点构建脚本（Jinja2 模板版）

用法:
    python build.py              # 构建全部
    python build.py --watch      # 监视模式，文件变化自动重建
    python build.py --clean      # 先清理输出目录再构建

依赖:
    pip install markdown pyyaml jinja2 pygments
"""

import os
import re
import sys
import shutil
import argparse
import urllib.parse
from markdown.extensions.toc import slugify_unicode
from pathlib import Path
from datetime import datetime

try:
    import markdown
    import yaml
    from jinja2 import Environment, FileSystemLoader
except ImportError as e:
    import traceback
    traceback.print_exc()
    print(f"\n导入失败: {e}")
    print("请先安装依赖: pip install markdown pyyaml jinja2 pygments")
    sys.exit(1)

from extensions import get_site_extensions


# ==================== 配置 ====================

BASE_DIR = Path(__file__).parent.resolve()
SRC_POSTS = BASE_DIR / "src" / "posts"
SRC_GUIDES = BASE_DIR / "src" / "guides"
OUT_BLOG = BASE_DIR / "blog"
OUT_GUIDES = BASE_DIR / "guides"
TEMPLATES = BASE_DIR / "templates"

# Jinja2 环境
jinja_env = Environment(loader=FileSystemLoader(str(TEMPLATES)))

# Markdown 扩展
# 1. 扩展名称列表（纯字符串）
MD_EXTENSIONS = [
    "tables",
    "fenced_code",
    "toc",
    "nl2br",
    "sane_lists",
    "extra",
]

# 2. 扩展参数配置字典
MD_EXTENSION_CONFIGS = {
    "toc": {
        "permalink": False,
        "slugify": slugify_unicode,
    }
}


# ==================== 工具函数 ====================

def parse_post_filename(filename):
    """尝试从旧文件名解析日期和 slug: YYYY-MM-DD-slug.md → (date, slug)。

    新 Frontmatter 模式下不再强制要求文件名格式；若解析失败返回 (None, None)，
    由 build_post 从 Frontmatter 或文件时间兜底。
    """
    match = re.match(r"(\d{4}-\d{2}-\d{2})-(.+)\.md$", filename)
    if match:
        return match.group(1), match.group(2)
    return None, None


def extract_frontmatter(content):
    """提取 YAML frontmatter，返回 (metadata, markdown_body)"""
    if content.startswith("---"):
        parts = content.split("---", 2)
        if len(parts) >= 3:
            try:
                meta = yaml.safe_load(parts[1]) or {}
                body = parts[2].strip()
                return meta, body
            except yaml.YAMLError:
                pass
    return {}, content


# ==================== 构建器 ====================

class SiteBuilder:
    def __init__(self):
        # 加载站点配置（攻略目录结构等）
        self.site_config = {}
        config_path = BASE_DIR / "site.yaml"
        if config_path.exists():
            try:
                self.site_config = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}
            except yaml.YAMLError as e:
                print(f"  ⚠ 无法解析 site.yaml: {e}")

        # 加载所有自定义扩展（传入 jinja_env 与 site_config）
        custom_exts = get_site_extensions(jinja_env=jinja_env, site_config=self.site_config)
        all_extensions = MD_EXTENSIONS + custom_exts

        self.md = markdown.Markdown(
            extensions=all_extensions,
            extension_configs=MD_EXTENSION_CONFIGS
        )
        self.posts = []
        self.guides = []

        self.guide_categories = self.site_config.get("guide_categories", [])
        self.valid_guide_category_slugs = {
            str(cat.get("slug", "")).strip()
            for cat in self.guide_categories
            if str(cat.get("slug", "")).strip()
        }

    def clean(self):
        """清理构建输出（保留手动编写的文件）"""
        # 清理 blog/ 下由构建生成的文件（保留 hello-world.html）
        if OUT_BLOG.exists():
            for item in OUT_BLOG.iterdir():
                if item.name != "hello-world.html":
                    if item.is_dir():
                        shutil.rmtree(item)
                    else:
                        item.unlink()

        # 清理 guides/ 下由构建生成的文件
        if OUT_GUIDES.exists():
            for item in OUT_GUIDES.iterdir():
                if item.is_dir():
                    shutil.rmtree(item)
                else:
                    item.unlink()

        print("✓ 清理完成")

    def build_post(self, md_path):
        """构建单篇文章（基于 Frontmatter，文件名格式不再强制）"""
        with open(md_path, "r", encoding="utf-8") as f:
            content = f.read()

        meta, body = extract_frontmatter(content)

        # slug：Frontmatter 优先，否则取文件名（不含 .md）
        slug = meta.get("slug", md_path.stem)

        # date：Frontmatter 优先，否则尝试文件名解析，最后用文件修改时间兜底
        raw_date = meta.get("date")
        date_str = str(raw_date) if raw_date else None
        if not date_str:
            date_str, _ = parse_post_filename(md_path.name)
        if not date_str:
            date_str = datetime.fromtimestamp(md_path.stat().st_mtime).strftime("%Y-%m-%d")

        # 渲染 Markdown
        self.md.reset()
        html_content = self.md.convert(body)

        # 收集元数据
        post_meta = {
            "title": meta.get("title", slug.replace("-", " ").title()),
            "date": date_str,
            "date_iso": date_str,
            "date_display": date_str,
            "slug": slug,
            "url": f"/blog/{slug}.html",
            "tags": meta.get("tags", []),
            "excerpt": meta.get("excerpt", ""),
        }
        self.posts.append(post_meta)

        # 渲染 Jinja2 模板
        template = jinja_env.get_template("post.html")
        html = template.render(
            title=post_meta["title"],
            category="文章",
            date_iso=post_meta["date_iso"],
            date_display=post_meta["date_display"],
            tags=post_meta["tags"],
            content=html_content,
            prev=None,
            next=None,
        )

        out_path = OUT_BLOG / f"{slug}.html"
        out_path.write_text(html, encoding="utf-8")
        print(f"  ✓ {md_path.name} → {out_path.relative_to(BASE_DIR)}")

    def _extract_guide_category(self, meta):
        """从 Frontmatter 中提取并校验 category；非法值直接抛异常。"""
        raw_category = meta.get("category")
        if raw_category is None:
            return ""
        category = str(raw_category).strip()
        if not category:
            return ""
        if category not in self.valid_guide_category_slugs:
            raise ValueError(f"无效的攻略分类: {raw_category}")
        return category

    def collect_guide(self, md_path):
        """读取单篇攻略源文件，校验分类，返回元数据（含已渲染正文）。"""
        with open(md_path, "r", encoding="utf-8") as f:
            content = f.read()

        meta, body = extract_frontmatter(content)
        slug = md_path.stem
        category = self._extract_guide_category(meta)

        # 核心：解析 Callout、Inline Styles、Tabs 及包裹层均在管道内部自动完成
        self.md.reset()
        html_content = self.md.convert(body)

        raw_updated = meta.get("updated")
        updated_str = str(raw_updated) if raw_updated else datetime.now().strftime("%Y-%m-%d")

        guide_meta = {
            "title": meta.get("title", slug.replace("-", " ").title()),
            "slug": slug,
            "url": f"/guides/{slug}.html",
            "game_version": meta.get("game_version", ""),
            "date_display": updated_str,
            "category": category,
            "html_content": html_content,
        }
        self.guides.append(guide_meta)
        return guide_meta

    def _group_guides(self):
        """按 category 分组；未填写的归入 uncategorized_pages。"""
        categorized = {slug: [] for slug in self.valid_guide_category_slugs}
        uncategorized = []
        for guide in self.guides:
            if guide["category"]:
                categorized[guide["category"]].append(guide)
            else:
                uncategorized.append(guide)
        # 保持顺序稳定
        for slug in categorized:
            categorized[slug].sort(key=lambda g: g["slug"])
        uncategorized.sort(key=lambda g: g["slug"])
        return categorized, uncategorized

    def render_guide_page(self, guide_meta, categorized, uncategorized):
        """渲染单篇攻略 HTML。"""
        template = jinja_env.get_template("guide.html")
        active_category = guide_meta["category"] or "uncategorized"
        html = template.render(
            title=guide_meta["title"],
            game_version=guide_meta["game_version"],
            date_display=guide_meta["date_display"],
            content=guide_meta["html_content"],
            guide_categories=self.guide_categories,
            categorized_pages=categorized,
            uncategorized_pages=uncategorized,
            current_slug=guide_meta["slug"],
            active_category_slug=active_category,
        )

        out_path = OUT_GUIDES / f"{guide_meta['slug']}.html"
        out_path.write_text(html, encoding="utf-8")
        print(f"  ✓ {out_path.name} → {out_path.relative_to(BASE_DIR)}")

    def build_articles_index(self):
        """生成文章列表页 blog/index.html"""
        self.posts.sort(key=lambda p: str(p["date"]), reverse=True)

        # 构建文章列表 HTML（内联在页面中）
        posts_html = ""
        for post in self.posts:
            tags_html = "".join(
                f'<a class="post-item__tag" href="#">{tag}</a>'
                for tag in post["tags"]
            )
            excerpt = post["excerpt"] or "暂无摘要"
            posts_html += f"""
            <article class="post-item">
                <div class="post-item__meta">
                    <time class="post-item__date" datetime="{post['date_iso']}">{post['date_display']}</time>
                    <div class="post-item__tags">{tags_html}</div>
                </div>
                <h3 class="post-item__title">
                    <a href="{post['url']}">{post['title']}</a>
                </h3>
                <p class="post-item__excerpt">{excerpt}</p>
            </article>
            """

        template = jinja_env.get_template("page.html")
        html = template.render(
            title="文章",
            content=f'<h1 class="page-title">文章</h1>\n<div class="post-list">{posts_html}</div>',
        )

        (OUT_BLOG / "index.html").write_text(html, encoding="utf-8")
        print(f"  ✓ blog/index.html 已生成（{len(self.posts)} 篇文章）")

    def build_guides_index(self, categorized, uncategorized):
        """生成攻略首页 guides/index.html（由 src/guides/index.md 渲染）。"""
        index_path = SRC_GUIDES / "index.md"
        if not index_path.exists():
            print("  ⚠ 未找到 src/guides/index.md，跳过攻略首页生成")
            return

        with open(index_path, "r", encoding="utf-8") as f:
            content = f.read()

        meta, body = extract_frontmatter(content)
        self.md.reset()
        html_content = self.md.convert(body)

        template = jinja_env.get_template("guide.html")
        html = template.render(
            title=meta.get("title", "攻略"),
            game_version="",
            date_display="",
            content=html_content,
            guide_categories=self.guide_categories,
            categorized_pages=categorized,
            uncategorized_pages=uncategorized,
            current_slug=None,
            active_category_slug=None,
        )

        OUT_GUIDES.mkdir(exist_ok=True)
        (OUT_GUIDES / "index.html").write_text(html, encoding="utf-8")
        print(f"  ✓ guides/index.html 已生成")

    def build_all(self):
        """执行完整构建"""
        print("=" * 50)
        print("开始构建站点...")
        print("=" * 50)

        OUT_BLOG.mkdir(exist_ok=True)
        OUT_GUIDES.mkdir(exist_ok=True)

        # 构建文章
        print("\n📄 构建文章...")
        if SRC_POSTS.exists():
            for md_file in sorted(SRC_POSTS.glob("*.md")):
                self.build_post(md_file)
        else:
            print("  ℹ 未找到文章源文件")

        # 收集攻略元数据（首页 index.md 不参与普通攻略构建）
        print("\n🎮 构建攻略...")
        guide_metas = []
        if SRC_GUIDES.exists():
            for md_file in sorted(SRC_GUIDES.glob("*.md")):
                if md_file.stem == "index":
                    continue
                guide_metas.append(self.collect_guide(md_file))
        else:
            print("  ℹ 未找到攻略源文件")

        # 按分类分组
        categorized, uncategorized = self._group_guides()

        # 渲染各攻略页面
        for guide_meta in guide_metas:
            self.render_guide_page(guide_meta, categorized, uncategorized)

        # 生成索引页
        print("\n📑 生成索引页...")
        self.build_articles_index()
        self.build_guides_index(categorized, uncategorized)

        print("\n" + "=" * 50)
        print("✅ 构建完成!")
        print(f"   文章: {len(self.posts)} 篇")
        print(f"   攻略: {len(self.guides)} 篇")
        print("=" * 50)


def watch_mode():
    """监视模式：文件变化时自动重建"""
    try:
        from watchdog.observers import Observer
        from watchdog.events import FileSystemEventHandler
    except ImportError:
        print("监视模式需要 watchdog: pip install watchdog")
        sys.exit(1)

    class RebuildHandler(FileSystemEventHandler):
        def __init__(self, builder):
            self.builder = builder
            self.last_build = 0

        def on_modified(self, event):
            if event.is_directory:
                return
            if event.src_path.endswith((".md", ".html", ".css", ".js")):
                now = datetime.now().timestamp()
                if now - self.last_build < 1:
                    return
                self.last_build = now
                print(f"\n📝 检测到变化: {event.src_path}")
                self.builder.posts.clear()
                self.builder.guides.clear()
                self.builder.build_all()

    builder = SiteBuilder()
    builder.build_all()

    print("\n👀 监视模式中... 按 Ctrl+C 退出")
    event_handler = RebuildHandler(builder)
    observer = Observer()
    observer.schedule(event_handler, str(SRC_POSTS), recursive=True)
    observer.schedule(event_handler, str(SRC_GUIDES), recursive=True)
    observer.schedule(event_handler, str(TEMPLATES), recursive=True)
    observer.start()

    try:
        while True:
            import time
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\n👋 已退出监视模式")
    observer.join()


# ==================== 入口 ====================

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Markdown → HTML 站点构建工具")
    parser.add_argument("--clean", action="store_true", help="构建前清理输出目录")
    parser.add_argument("--watch", action="store_true", help="监视文件变化自动重建")
    args = parser.parse_args()

    builder = SiteBuilder()

    if args.clean:
        builder.clean()

    if args.watch:
        watch_mode()
    else:
        builder.build_all()
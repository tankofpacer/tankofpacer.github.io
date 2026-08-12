/**
 * components.js — 侧边栏组件自动渲染 + Tab 组件交互
 *
 * 用法：在每个页面的 </body> 前引入：
 *   <script src="/assets/js/components.js"></script>
 *
 * 页面加载后自动插入侧边栏并绑定事件，无需额外调用。
 */

(function () {
    'use strict';

    // ==================== 侧边栏导航配置 ====================
    const NAV_ITEMS = [
        { href: '/',        icon: '🏠', label: '主页' },
        { href: '/blog/',        icon: '📄', label: '文章' },
        { href: '/guides/',       icon: '🎮', label: '攻略' },
        { href: '/tools.html',   icon: '🔧', label: '工具' },
    ];

    // ==================== 构建侧边栏 HTML ====================
    function buildSidebar() {
        const currentPath = window.location.pathname;

        const navList = NAV_ITEMS.map(function (item) {
            let activeClass = '';
            if (item.href === '/' && (currentPath === '/' || currentPath === '/index.html')) {
                activeClass = 'is-active';
            } else if (item.href !== '/' && currentPath.startsWith(item.href)) {
                activeClass = 'is-active';
            }
            return (
                '<li class="sidebar__nav-item">' +
                    '<a class="sidebar__nav-link ' + activeClass + '" href="' + item.href + '">' +
                        '<span class="sidebar__nav-icon">' + item.icon + '</span>' +
                        '<span>' + item.label + '</span>' +
                    '</a>' +
                '</li>'
            );
        }).join('');

        const aboutActive = currentPath.startsWith('/about.html') ? 'is-active' : '';

        return (
            '<div class="sidebar-overlay"></div>' +
            '<aside class="sidebar">' +
                '<div class="sidebar__header">' +
                    '<a href="/" class="sidebar__brand">Tankofpacer</a>' +
                    '<button class="sidebar__close js-sidebar-close" aria-label="关闭侧边栏">✕</button>' +
                '</div>' +
                '<ul class="sidebar__nav">' + navList + '</ul>' +
                '<hr class="sidebar__divider">' +
                '<div class="sidebar__about">' +
                    '<a class="sidebar__about-link ' + aboutActive + '" href="/about.html">' +
                        '<span class="sidebar__nav-icon">👤</span>' +
                        '<span>关于</span>' +
                    '</a>' +
                '</div>' +
            '</aside>'
        );
    }

    // ==================== 攻略目录折叠持久化 ====================
    function initGuideToc() {
        var toc = document.querySelector('.guide-toc__nav');
        if (!toc) return;

        var activeItem = toc.querySelector('.guide-toc__item.is-active');
        var activeCategory = activeItem ? activeItem.closest('.guide-toc__category') : null;
        var activeSlug = activeCategory ? activeCategory.dataset.slug : null;

        var storageKey = 'guide-toc-open';
        var openSlugs = [];
        try {
            openSlugs = JSON.parse(localStorage.getItem(storageKey)) || [];
            if (!Array.isArray(openSlugs)) openSlugs = [];
        } catch (e) {
            openSlugs = [];
        }

        var detailsList = toc.querySelectorAll('.guide-toc__category');
        detailsList.forEach(function (details) {
            var slug = details.dataset.slug;

            // 含有当前激活页面的分类强制展开；其余按 localStorage 还原
            if (slug && slug === activeSlug) {
                details.open = true;
            } else {
                details.open = slug ? openSlugs.indexOf(slug) !== -1 : false;
            }

            details.addEventListener('toggle', function () {
                var current = [];
                try {
                    current = JSON.parse(localStorage.getItem(storageKey)) || [];
                    if (!Array.isArray(current)) current = [];
                } catch (e) {
                    current = [];
                }

                if (details.open) {
                    if (current.indexOf(slug) === -1) current.push(slug);
                } else {
                    current = current.filter(function (s) { return s !== slug; });
                }
                localStorage.setItem(storageKey, JSON.stringify(current));
            });
        });
    }

    // ==================== Tab 组件 ====================
    function initTabs() {
        document.querySelectorAll('.tab-group').forEach(function (group) {
            var buttons = group.querySelectorAll('.tab-btn');
            var panels = group.querySelectorAll('.tab-panel');

            buttons.forEach(function (btn) {
                btn.addEventListener('click', function () {
                    var target = btn.dataset.tab;

                    buttons.forEach(function (b) { b.classList.remove('active'); });
                    panels.forEach(function (p) { p.classList.remove('active'); });

                    btn.classList.add('active');
                    var panel = group.querySelector('.tab-panel[data-tab="' + target + '"]');
                    if (panel) panel.classList.add('active');
                });
            });
        });
    }

    // ==================== 交互逻辑 ====================
    function init() {
        // 插入侧边栏
        document.body.insertAdjacentHTML('afterbegin', buildSidebar());

        const sidebar = document.querySelector('.sidebar');
        const overlay = document.querySelector('.sidebar-overlay');
        const openBtn = document.querySelector('.js-sidebar-open');
        const closeBtn = document.querySelector('.js-sidebar-close');

        function open() {
            if (!sidebar || !overlay) return;
            sidebar.classList.add('is-open');
            overlay.classList.add('is-visible');
            document.body.style.overflow = 'hidden';
        }

        function close() {
            if (!sidebar || !overlay) return;
            sidebar.classList.remove('is-open');
            overlay.classList.remove('is-visible');
            document.body.style.overflow = '';
        }

        if (openBtn) openBtn.addEventListener('click', open);
        if (closeBtn) closeBtn.addEventListener('click', close);
        if (overlay) overlay.addEventListener('click', close);

        document.addEventListener('keydown', function (e) {
            if (e.key === 'Escape') close();
        });

        // 初始化攻略目录折叠状态
        initGuideToc();

        // 初始化 Tab 组件
        initTabs();
    }

    // DOM 就绪后执行
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }
})();

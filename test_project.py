import unittest
import os
import sys
import re

# ─── Helpers ──────────────────────────────────────────────────────────────────
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))


def read(rel_path: str) -> str:
    full = os.path.join(PROJECT_ROOT, rel_path)
    with open(full, encoding="utf-8") as f:
        return f.read()


# ══════════════════════════════════════════════════════════════════════════════
# 1. Структура проекта
# ══════════════════════════════════════════════════════════════════════════════
class TestProjectStructure(unittest.TestCase):
    """Проверяет наличие всех необходимых файлов и папок"""

    def test_root_exists(self):
        """Корневая папка проекта существует"""
        self.assertTrue(os.path.isdir(PROJECT_ROOT))

    def test_index_html(self):
        """index.html существует в корне"""
        self.assertTrue(os.path.isfile(os.path.join(PROJECT_ROOT, "index.html")))

    def test_css_dir(self):
        self.assertTrue(os.path.isdir(os.path.join(PROJECT_ROOT, "css")))

    def test_js_dir(self):
        self.assertTrue(os.path.isdir(os.path.join(PROJECT_ROOT, "js")))

    def test_pages_dir(self):
        self.assertTrue(os.path.isdir(os.path.join(PROJECT_ROOT, "pages")))

    def test_github_workflow_dir(self):
        self.assertTrue(os.path.isdir(os.path.join(PROJECT_ROOT, ".github", "workflows")))

    # CSS files
    def test_css_style(self):
        self.assertTrue(os.path.isfile(os.path.join(PROJECT_ROOT, "css", "style.css")))

    def test_css_auth(self):
        self.assertTrue(os.path.isfile(os.path.join(PROJECT_ROOT, "css", "auth.css")))

    def test_css_dashboard(self):
        self.assertTrue(os.path.isfile(os.path.join(PROJECT_ROOT, "css", "dashboard.css")))

    def test_css_subjects(self):
        self.assertTrue(os.path.isfile(os.path.join(PROJECT_ROOT, "css", "subjects.css")))

    # JS files
    def test_js_storage(self):
        self.assertTrue(os.path.isfile(os.path.join(PROJECT_ROOT, "js", "storage.js")))

    def test_js_ui(self):
        self.assertTrue(os.path.isfile(os.path.join(PROJECT_ROOT, "js", "ui.js")))

    def test_js_sidebar(self):
        self.assertTrue(os.path.isfile(os.path.join(PROJECT_ROOT, "js", "sidebar.js")))

    # HTML pages
    def test_page_dashboard(self):
        self.assertTrue(os.path.isfile(os.path.join(PROJECT_ROOT, "pages", "dashboard.html")))

    def test_page_login(self):
        self.assertTrue(os.path.isfile(os.path.join(PROJECT_ROOT, "pages", "login.html")))

    def test_page_register(self):
        self.assertTrue(os.path.isfile(os.path.join(PROJECT_ROOT, "pages", "register.html")))

    def test_page_subjects(self):
        self.assertTrue(os.path.isfile(os.path.join(PROJECT_ROOT, "pages", "subjects.html")))

    # GitHub Actions workflow
    def test_github_workflow_file(self):
        workflows = os.path.join(PROJECT_ROOT, ".github", "workflows")
        yml_files = [f for f in os.listdir(workflows) if f.endswith((".yml", ".yaml"))]
        self.assertGreater(len(yml_files), 0, "Нет .yml файлов в .github/workflows")


# ══════════════════════════════════════════════════════════════════════════════
# 2. Контент HTML-страниц
# ══════════════════════════════════════════════════════════════════════════════
class TestHTMLContent(unittest.TestCase):
    """Проверяет корректность содержимого HTML-файлов"""

    def test_index_redirect_logic(self):
        """index.html содержит логику редиректа"""
        content = read("index.html")
        self.assertIn("getSession", content)
        self.assertIn("dashboard.html", content)
        self.assertIn("login.html", content)

    def test_index_loads_storage_js(self):
        """index.html подключает storage.js"""
        content = read("index.html")
        self.assertIn("storage.js", content)

    def test_login_has_form(self):
        """login.html содержит форму входа"""
        content = read("pages/login.html")
        self.assertIn('<form', content)
        self.assertIn('id="login-form"', content)

    def test_login_has_email_field(self):
        content = read("pages/login.html")
        self.assertIn('type="email"', content)

    def test_login_has_password_field(self):
        content = read("pages/login.html")
        self.assertIn('type="password"', content)

    def test_login_links_to_register(self):
        content = read("pages/login.html")
        self.assertIn("register.html", content)

    def test_login_has_demo_account(self):
        """login.html содержит тестовый аккаунт"""
        content = read("pages/login.html")
        self.assertIn("student@studytrack.kz", content)

    def test_register_has_form(self):
        content = read("pages/register.html")
        self.assertIn('id="register-form"', content)

    def test_register_has_name_field(self):
        content = read("pages/register.html")
        self.assertIn('id="name"', content)

    def test_register_has_confirm_password(self):
        content = read("pages/register.html")
        self.assertIn('id="password2"', content)

    def test_register_links_to_login(self):
        content = read("pages/register.html")
        self.assertIn("login.html", content)

    def test_dashboard_has_stats_grid(self):
        """dashboard.html содержит блок статистики"""
        content = read("pages/dashboard.html")
        self.assertIn('class="stats-grid"', content)

    def test_dashboard_has_stat_subjects(self):
        content = read("pages/dashboard.html")
        self.assertIn('id="stat-subjects"', content)

    def test_dashboard_has_greeting(self):
        content = read("pages/dashboard.html")
        self.assertIn('greeting', content)

    def test_dashboard_has_progress_bar(self):
        content = read("pages/dashboard.html")
        self.assertIn('progress-bar', content)

    def test_subjects_has_grid(self):
        """subjects.html содержит сетку предметов"""
        content = read("pages/subjects.html")
        self.assertIn('id="subjects-grid"', content)

    def test_subjects_has_add_button(self):
        content = read("pages/subjects.html")
        self.assertIn('id="add-subject-btn"', content)

    def test_subjects_has_modal(self):
        content = read("pages/subjects.html")
        self.assertIn('id="subject-modal"', content)

    def test_subjects_has_delete_modal(self):
        content = read("pages/subjects.html")
        self.assertIn('id="delete-modal"', content)

    def test_all_pages_have_charset(self):
        """Все HTML страницы объявляют UTF-8"""
        pages = ["index.html", "pages/login.html", "pages/register.html",
                 "pages/dashboard.html", "pages/subjects.html"]
        for page in pages:
            with self.subTest(page=page):
                content = read(page)
                self.assertIn('charset="UTF-8"', content, f"{page} не содержит charset=UTF-8")

    def test_all_pages_have_viewport(self):
        """Все страницы кроме index.html имеют viewport meta"""
        pages = ["pages/login.html", "pages/register.html",
                 "pages/dashboard.html", "pages/subjects.html"]
        for page in pages:
            with self.subTest(page=page):
                content = read(page)
                self.assertIn('name="viewport"', content, f"{page} не имеет viewport meta")


# ══════════════════════════════════════════════════════════════════════════════
# 3. JavaScript-файлы
# ══════════════════════════════════════════════════════════════════════════════
class TestJavaScript(unittest.TestCase):
    """Проверяет корректность JavaScript-логики"""

    def test_storage_has_db_constants(self):
        """storage.js содержит константы БД"""
        content = read("js/storage.js")
        self.assertIn("st_users", content)
        self.assertIn("st_session", content)
        self.assertIn("st_subjects", content)

    def test_storage_has_register_user(self):
        content = read("js/storage.js")
        self.assertIn("registerUser", content)

    def test_storage_has_login_user(self):
        content = read("js/storage.js")
        self.assertIn("loginUser", content)

    def test_storage_has_logout(self):
        content = read("js/storage.js")
        self.assertIn("function logout", content)

    def test_storage_has_get_session(self):
        content = read("js/storage.js")
        self.assertIn("function getSession", content)

    def test_storage_has_require_auth(self):
        content = read("js/storage.js")
        self.assertIn("function requireAuth", content)

    def test_storage_has_subject_crud(self):
        """storage.js содержит CRUD операции для предметов"""
        content = read("js/storage.js")
        for fn in ["getSubjects", "saveSubjects", "addSubject", "updateSubject", "deleteSubject"]:
            with self.subTest(fn=fn):
                self.assertIn(fn, content)

    def test_storage_uses_localstorage(self):
        content = read("js/storage.js")
        self.assertIn("localStorage", content)

    def test_storage_uses_uuid(self):
        """storage.js использует crypto.randomUUID для уникальных ID"""
        content = read("js/storage.js")
        self.assertIn("randomUUID", content)

    def test_ui_has_toast(self):
        """ui.js содержит систему уведомлений"""
        content = read("js/ui.js")
        self.assertIn("showToast", content)
        self.assertIn("toast-container", content)

    def test_ui_has_modal_helpers(self):
        content = read("js/ui.js")
        self.assertIn("openModal", content)
        self.assertIn("closeModal", content)

    def test_ui_has_color_palette(self):
        content = read("js/ui.js")
        self.assertIn("SUBJECT_COLORS", content)

    def test_ui_has_emoji_list(self):
        content = read("js/ui.js")
        self.assertIn("SUBJECT_EMOJIS", content)

    def test_ui_has_greeting_fn(self):
        content = read("js/ui.js")
        self.assertIn("getGreeting", content)

    def test_ui_has_format_date(self):
        content = read("js/ui.js")
        self.assertIn("formatDate", content)

    def test_sidebar_has_render_fn(self):
        content = read("js/sidebar.js")
        self.assertIn("renderSidebar", content)

    def test_sidebar_has_nav_items(self):
        """sidebar.js содержит пункты навигации"""
        content = read("js/sidebar.js")
        self.assertIn("dashboard.html", content)
        self.assertIn("subjects.html", content)

    def test_sidebar_has_logout_btn(self):
        content = read("js/sidebar.js")
        self.assertIn("logout-btn", content)


# ══════════════════════════════════════════════════════════════════════════════
# 4. CSS-стили
# ══════════════════════════════════════════════════════════════════════════════
class TestCSS(unittest.TestCase):
    """Проверяет наличие ключевых CSS-классов и переменных"""

    def test_style_has_css_variables(self):
        """style.css содержит CSS-переменные"""
        content = read("css/style.css")
        self.assertIn(":root", content)
        self.assertIn("--bg:", content)
        self.assertIn("--accent:", content)

    def test_style_has_google_fonts(self):
        """style.css подключает Google Fonts"""
        content = read("css/style.css")
        self.assertIn("fonts.googleapis.com", content)

    def test_style_has_sidebar(self):
        """style.css содержит стили сайдбара"""
        content = read("css/style.css")
        self.assertIn(".sidebar", content)

    def test_style_has_modal(self):
        content = read("css/style.css")
        self.assertIn(".modal", content)

    def test_style_has_toast(self):
        content = read("css/style.css")
        self.assertIn(".toast", content)

    def test_style_has_btn_classes(self):
        content = read("css/style.css")
        self.assertIn(".btn-primary", content)
        self.assertIn(".btn-secondary", content)

    def test_style_has_responsive(self):
        """style.css содержит медиа-запросы"""
        content = read("css/style.css")
        self.assertIn("@media", content)

    def test_auth_css_has_card(self):
        content = read("css/auth.css")
        self.assertIn(".auth-card", content)

    def test_auth_css_has_submit_btn(self):
        content = read("css/auth.css")
        self.assertIn(".auth-submit", content)

    def test_auth_css_has_animation(self):
        content = read("css/auth.css")
        self.assertIn("@keyframes", content)

    def test_dashboard_css_has_stats_grid(self):
        content = read("css/dashboard.css")
        self.assertIn(".stats-grid", content)

    def test_dashboard_css_has_stat_card(self):
        content = read("css/dashboard.css")
        self.assertIn(".stat-card", content)

    def test_subjects_css_has_grid(self):
        content = read("css/subjects.css")
        self.assertIn(".subjects-grid", content)

    def test_subjects_css_has_color_picker(self):
        content = read("css/subjects.css")
        self.assertIn(".color-dot", content)


# ══════════════════════════════════════════════════════════════════════════════
# 5. Связи между страницами
# ══════════════════════════════════════════════════════════════════════════════
class TestPageLinks(unittest.TestCase):
    """Проверяет правильность ссылок между страницами"""

    def test_all_pages_link_style_css(self):
        pages = ["pages/login.html", "pages/register.html",
                 "pages/dashboard.html", "pages/subjects.html"]
        for page in pages:
            with self.subTest(page=page):
                content = read(page)
                self.assertIn("../css/style.css", content)

    def test_login_links_storage_js(self):
        content = read("pages/login.html")
        self.assertIn("../js/storage.js", content)

    def test_login_links_ui_js(self):
        content = read("pages/login.html")
        self.assertIn("../js/ui.js", content)

    def test_dashboard_links_sidebar_js(self):
        content = read("pages/dashboard.html")
        self.assertIn("../js/sidebar.js", content)

    def test_subjects_links_sidebar_js(self):
        content = read("pages/subjects.html")
        self.assertIn("../js/sidebar.js", content)

    def test_dashboard_links_dashboard_css(self):
        content = read("pages/dashboard.html")
        self.assertIn("../css/dashboard.css", content)

    def test_subjects_links_subjects_css(self):
        content = read("pages/subjects.html")
        self.assertIn("../css/subjects.css", content)


# ══════════════════════════════════════════════════════════════════════════════
# 6. Окружение Python
# ══════════════════════════════════════════════════════════════════════════════
class TestEnvironment(unittest.TestCase):
    """Базовые проверки окружения"""

    def test_python_version(self):
        self.assertGreaterEqual(sys.version_info.major, 3)

    def test_python_version_minor(self):
        """Python 3.8+"""
        self.assertGreaterEqual(sys.version_info.minor, 8)

    def test_os_module(self):
        import os
        self.assertTrue(hasattr(os, "path"))

    def test_json_module(self):
        import json
        self.assertTrue(hasattr(json, "loads"))
        self.assertTrue(hasattr(json, "dumps"))

    def test_re_module(self):
        import re
        pattern = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
        self.assertTrue(pattern.match("test@example.com"))
        self.assertFalse(pattern.match("invalid-email"))


if __name__ == "__main__":
    unittest.main(verbosity=2)

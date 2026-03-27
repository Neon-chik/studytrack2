# 📚 StudyTrack

> Веб-приложение для отслеживания учебного прогресса студентов

[![🧪 Tests](https://github.com/YOUR_USERNAME/studytrack2/actions/workflows/tests.yml/badge.svg)](https://github.com/YOUR_USERNAME/studytrack2/actions/workflows/tests.yml)
[![Test Report](https://img.shields.io/badge/Test%20Report-GitHub%20Pages-brightgreen)](https://YOUR_USERNAME.github.io/studytrack2/)

---

## 🚀 Запуск проекта

Просто откройте `index.html` в браузере — приложение автоматически перенаправит на страницу входа или дашборд.

### Тестовый аккаунт
| Поле | Значение |
|------|----------|
| Email | `student@studytrack.kz` |
| Пароль | `student123` |

---

## 📁 Структура проекта

```
studytrack2/
├── index.html              # Точка входа (редирект)
├── css/
│   ├── style.css           # Глобальные стили, CSS-переменные
│   ├── auth.css            # Стили страниц авторизации
│   ├── dashboard.css       # Стили дашборда
│   └── subjects.css        # Стили страницы предметов
├── js/
│   ├── storage.js          # Работа с localStorage (CRUD)
│   ├── ui.js               # Утилиты UI (toast, modal, пикеры)
│   └── sidebar.js          # Рендер боковой навигации
├── pages/
│   ├── login.html          # Страница входа
│   ├── register.html       # Страница регистрации
│   ├── dashboard.html      # Дашборд
│   └── subjects.html       # Управление предметами
├── .github/
│   └── workflows/
│       └── tests.yml       # GitHub Actions CI/CD
├── test_project.py         # Тесты (unittest)
└── README.md
```

---

## ✨ Функциональность

- **Регистрация и вход** — хранение пользователей в localStorage
- **Дашборд** — статистика предметов и прогресса
- **Предметы** — добавление, редактирование, удаление с выбором цвета и эмодзи
- **Сайдбар** — навигация с информацией о пользователе и кнопкой выхода

---

## 🧪 Тесты

Проект использует **pytest** с автоматической публикацией результатов через GitHub Actions.

### Запуск тестов локально

```bash
# Установить зависимости
pip install pytest pytest-html

# Запустить все тесты
pytest test_project.py -v

# Запустить с HTML-отчётом
pytest test_project.py --html=report.html --self-contained-html -v
```

### Категории тестов

| Категория | Описание |
|-----------|----------|
| `TestProjectStructure` | Проверка наличия файлов и папок |
| `TestHTMLContent` | Корректность содержимого HTML |
| `TestJavaScript` | Проверка JS-функций и логики |
| `TestCSS` | Наличие CSS-классов и переменных |
| `TestPageLinks` | Правильность ссылок между страницами |
| `TestEnvironment` | Проверка Python-окружения |

### Результаты в GitHub

После каждого `push` или `pull request`:
- ✅ Результаты отображаются во вкладке **Actions**
- 📊 Детальный HTML-отчёт доступен как **artifact** (скачать в Actions → Run → Artifacts)
- 🌐 Актуальный отчёт публикуется на **GitHub Pages**

---

## ⚙️ Настройка GitHub Pages для отчётов

1. Залейте репозиторий на GitHub
2. Перейдите в **Settings → Pages**
3. В **Source** выберите **GitHub Actions**
4. После первого успешного push отчёт будет доступен по адресу:  
   `https://YOUR_USERNAME.github.io/studytrack2/`

> **Замените** `YOUR_USERNAME` на ваш GitHub username в этом README и в badge-ссылках выше.

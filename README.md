# 🧪 QA Automation Project — E-Mall.by Testing Framework

## 📖 Описание проекта
Этот проект — учебный фреймворк для автоматизированного тестирования сайта [emall.by](https://emall.by).  
Он создан в рамках подготовки к проверке знаний QA-инженера и демонстрирует умение:
- строить собственный тестовый фреймворк на Python + Selenium + Pytest;
- использовать **Allure** для отчётности;
- применять **Page Object Model (POM)** и вспомогательные утилиты;
- работать с ожиданиями, обработкой ошибок и локаторами.

---

## 🧩 Технологии
- 🐍 **Python 3.9+**
- 💻 **Selenium WebDriver**
- 🧠 **Pytest**
- 📊 **Allure Report**
- ⚙️ **Page Object Model (POM)**

---

## 🗂️ Структура проекта
qa_project/
│
├── tests/                  # Тесты (категории, поиск и др.)
│   ├── test_category.py
│   └── test_search.py
│
├── pages/                  # Page Object модели
│   └── category_page.py
│
├── locators/               # CSS и XPath локаторы
│   └── category_locators.py
│
├── utils/                  # Вспомогательные функции
│   └── helpers.py
│
├── conftest.py             # Настройка pytest и фикстуры
├── pytest.ini              # Конфигурация pytest
├── requirements.txt        # Зависимости проекта
└── README.md               # Этот файл

---

## 🚀 Запуск тестов

### 1️⃣ Установи зависимости:
```bash
pip install -r requirements.txt

2️⃣ Запусти тесты:
pytest --alluredir=allure-results -v

3️⃣ Сформируй Allure-отчёт:
allure serve allure-results

✅ Тесты включают
	•	Проверку корректного открытия категорий (например, «Смартфоны», «Ноутбуки»);
	•	Проверку работы поиска по сайту;
	•	Проверку отображения карточек товаров;
	•	Автоматическое снятие скриншотов при ошибках.

⸻

🧠 Автор

Дмитрий Миросников
QA Automation Engineer (учебный проект, 2025)

⸻

🌟 Дополнительно
	•	Все тесты используют надёжные ожидания и обработку ошибок;
	•	Код адаптирован под ChromeDriver;
	•	Проект можно легко расширить под другие сайты или тест-кейсы.
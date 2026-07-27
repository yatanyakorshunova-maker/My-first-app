[app]

# Название приложения (будет видно на телефоне)
title = Моё приложение

# Внутреннее имя пакета (латиница, без пробелов)
package.name = myfirstapp

# Домен для уникальности пакета
package.domain = org.myorg

# Основной файл приложения
source.dir = .

# Какие расширения файлов включить в сборку
source.include_exts = py,png,jpg,kv,ttf

# Библиотеки, которые нужны приложению
requirements = python3,kivy

# Ориентация экрана: portrait (вертикальная) или landscape (горизонтальная)
orientation = portrait

# Полноэкранный режим (1 = да, 0 = нет)
fullscreen = 1

# Разрешения для Android
android.permissions = INTERNET

# Целевая версия Android API
android.api = 33

# Архитектуры процессора
android.archs = armeabi-v7a, arm64-v8a

# Иконка приложения (если есть)
# icon.filename = icon.png

# Цвет заставки при запуске
# android.presplash_color = #FFFFFF

# Минимальная версия Android
android.minapi = 21

# Версия приложения
android.version_code = 1
android.version_name = 1.0

# Путь к папке с ресурсами
# android.add_src =

# Сервисы и дополнительные настройки
# android.gradle_dependencies =

# Логгирование
log_level = 2

# Включить отладку
# android.debug = 1

# Отключить автоматическую проверку обновлений
# android.auto_whitelist = 1

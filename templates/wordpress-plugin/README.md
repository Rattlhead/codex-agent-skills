# Дополнение шаблона: WordPress-плагин

Это условный профиль разработки, а не готовый плагин, тема или универсальный WordPress-стенд. Он не устанавливается автоматически вместе с [универсальным шаблоном](../README.md). Исходники, версии, зависимости, имена, лицензия и среда выбираются по договору конкретного проекта. WooCommerce не требуется для обычного плагина.

## Настройка по одной ссылке

Откройте чат в целевом проекте и дайте ссылку на этот репозиторий с запросом:

> Настрой или обнови правила разработки этого WordPress-плагина на основе универсального шаблона и профиля WordPress-плагина. Определи фактический runtime и репозиторий плагина, сохрани локальные инструкции и незавершённые изменения. Учитывай установленные навыки только по назначению. WooCommerce и multisite добавляй по применимости. Не меняй код плагина, production, БД, глобальные настройки, версии и зависимости без отдельного задания. Проверь маршрут, итоговый diff, ссылки и перечисли подтверждённые возможности/непроверенные ограничения.

1. Найди целевой плагин и его bootstrap; если это полный сайт, не применяй плагинные правила ко всем компонентам. Для нового плагина уточни назначение, идентификаторы, поддерживаемые версии, необходимые интеграции, данные и способ распространения; не создавай произвольную реализацию по одному запросу настройки правил.
2. Примени [универсальный шаблон по ссылке](../README.md#применение-шаблона-по-ссылке) или сопоставь действующие правила. Сохрани фактический маршрут выбранной среды, в том числе override и локальные дочерние инструкции. Используй уже установленные навыки текущей среды по назначению.
3. Добавь [профиль WordPress](agent-rules/wordpress-plugin.md) в `agent-rules/wordpress-plugin.md` целевого проекта, если там ещё нет эквивалентного правила. Если такой путь существует (включая символическую ссылку), сначала разберись и вноси только необходимую согласованную правку; не копируй поверх локального текста. Добавь в таблицу фактически читаемого корневого маршрута условную строку (или эквивалентное условие в существующем формате):

   `| Работа с WordPress-плагином | [WordPress-плагин](agent-rules/wordpress-plugin.md) |`

   Путь относится к корневому файлу проекта; поправь относительную ссылку, если правила находятся иначе. Профиль, не относящийся к текущей задаче, не загружается. Не создавай новый менеджер или второй набор правил.
4. Проверь diff, доступность профиля и существующих тестовых команд в нужной локальной среде. Не запускай рабочий сайт, live API, миграции, установку зависимостей и тесты с боевыми данными ради проверки инструкций. В новой сессии отдельно подтверди обнаружение нужных навыков и маршрута.

## Разработка и приёмка

Для фактической реализации используй существующий формат проекта: небольшой bootstrap, код в обоснованных модулях, тесты и сборка только по требованию. Проверки выбирай по [профилю](agent-rules/wordpress-plugin.md): штатный lint и тесты, при наличии WordPress/Woo стенда — активация, обновление, права, ошибки, UI и нужные интеграции; перед выпуском проверь содержимое архива и установку на изолированном сайте. PHPUnit, WPCS, WordPress Plugin Check, WP-CLI, браузерный runner, Composer/Node/Docker используйте, если они нужны и уже доступны или согласованы; этот профиль не добавляет зависимости, CI или обязательный контейнер. Проверка не даёт разрешения публиковать релиз.

## Первичные справочники

Открывай нужные разделы по фактической задаче и версиям; ссылки не задают обязательную технологию.


- WordPress: [практики плагинов](https://developer.wordpress.org/plugins/plugin-basics/best-practices/), [заголовки](https://developer.wordpress.org/plugins/plugin-basics/header-requirements/), [hooks](https://developer.wordpress.org/plugins/hooks/), [активация/деактивация](https://developer.wordpress.org/plugins/plugin-basics/activation-deactivation-hooks/), [uninstall](https://developer.wordpress.org/plugins/plugin-basics/uninstall-methods/).
- Безопасность и API: [Security](https://developer.wordpress.org/apis/security/), [nonces](https://developer.wordpress.org/apis/security/nonces/), [wpdb::prepare](https://developer.wordpress.org/reference/classes/wpdb/prepare/), [REST endpoints](https://developer.wordpress.org/rest-api/extending-the-rest-api/adding-custom-endpoints/).
- Данные и интерфейс: [Privacy](https://developer.wordpress.org/plugins/privacy/), [i18n](https://developer.wordpress.org/plugins/internationalization/how-to-internationalize-your-plugin/), [accessibility](https://make.wordpress.org/accessibility/handbook/accessibility-guidelines/).
- WooCommerce: [CRUD](https://developer.woocommerce.com/docs/best-practices/data-management/crud-objects), [HPOS](https://developer.woocommerce.com/docs/features/orders/high-performance-order-storage/recipe-book/), [Cart/Checkout Blocks](https://developer.woocommerce.com/docs/block-development/extensible-blocks/cart-and-checkout-blocks/).
- Проверки и инструменты: [WP-CLI plugin tests](https://developer.wordpress.org/cli/commands/scaffold/plugin-tests/), [wp-env](https://developer.wordpress.org/block-editor/reference-guides/packages/packages-env/), [WPCS](https://developer.wordpress.org/coding-standards/wordpress-coding-standards/php/), [официальные WordPress agent skills](https://github.com/WordPress/agent-skills). Генератор тестов и его установочный скрипт могут писать файлы и БД: не запускай их поверх существующих тестов или на реальном сайте.

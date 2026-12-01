---
name: contract-first-delivery
description: Реализует функции contract-first и test-first через OpenAPI, AsyncAPI, JSON Schema, protobuf или формальные DB interfaces; синхронизирует backend/frontend и проверяет совместимость. Использовать для API, событий, интеграций и задач, меняющих межкомпонентные границы.
---

# Поставка от контракта

Границы workspace и однократная обработка исходников — в `sdd-orchestrator`. Как писать падающий тест и не подменять его слабым — в `sdd-craft`.

## Порядок работы

1. Прочитай утверждённые requirement, plan и назначенную атомарную task.
2. Сначала измени контракт на границе, которую уже вызывает другой компонент или внешний клиент. Внутри одного компонента контракт — тип или функция вызывающего. Отдельный файл и генератор ради одного поля не заводи.
3. Сравни с явно указанным released/merge-base contract и добавь linting схемы и compatibility checks.
4. Добавь contract tests для consumer/provider или проверку компиляции generated client, падающие до реализации; покрой принимаемые и отклоняемые примеры.
5. Реализуй минимально необходимые изменения provider и consumer.
6. Запусти проверки этого контракта и весь сценарий, внутри которого изменение. Чужие сценарии не гоняй.
7. Приложи точное evidence и сообщи assumptions; не принимай собственную работу.

## Правила контрактов

- Поддерживай один authoritative source и генерируй производные types/clients.
- Проверяй requests и responses на trust boundaries.
- Явно определяй errors, pagination, filtering, idempotency, authz и timestamps.
- Определяй event keys, область ordering, delivery semantics, versioning и replay behavior.
- Предпочитай аддитивную совместимую эволюцию; удаления и семантические изменения оформляй как явные migrations.
- Предотвращай drift в CI повторной генерацией и проверкой чистого diff.
- Не раскрывай модели хранения базы данных как public API случайно.

## Координация consumer и provider

Назови каждый затронутый consumer и механизм его проверки. Используй examples и fixtures, полученные из контракта, а не скопированные вручную структуры. Убедись, что provider выполняет опубликованные ожидания consumers и generated clients компилируются, где применимо. Проверяй поддерживаемые и отклоняемые входы. Для несовместимых изменений документируй затронутых consumers, migration window, порядок rollout и rollback behavior.

## Передача результата

Верни пути контрактов и baseline сравнения, результат compatibility, матрицу затронутых consumers, generated artifacts, запущенные tests, implementation diff, покрытые requirements и остаточные consumer risks.

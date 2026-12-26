<a name="top"></a>
<h1 align="center">Project Cards</h1>
<p align="center">Plan work with Markdown cards and validate dependencies with a Python CLI.<br>Планируйте работу в Markdown и проверяйте зависимости через Python CLI.<br><em>SKILL.md · Python 3.10+ · Mermaid</em></p>

<p align="center">
<a href="https://github.com/NikitaLozinsky/project-cards/actions/workflows/offline.yml"><img alt="Offline checks" src="https://github.com/NikitaLozinsky/project-cards/actions/workflows/offline.yml/badge.svg?branch=main"></a>
<a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/License-MIT-3F826B?style=flat-square"></a>
<a href="https://github.com/NikitaLozinsky/project-cards/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/NikitaLozinsky/project-cards?style=flat-square&color=C69A54"></a>
<a href="https://github.com/NikitaLozinsky/project-cards/issues"><img alt="Issues" src="https://img.shields.io/github/issues/NikitaLozinsky/project-cards?style=flat-square&color=C69A54"></a>
</p>
<p align="center">
<img alt="Markdown" src="https://img.shields.io/badge/Markdown-222222?style=flat-square">
<img alt="Python" src="https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square">
<img alt="README languages" src="https://img.shields.io/badge/README-EN%20%2F%20RU-3F826B?style=flat-square">
</p>
<p align="center"><a href="#english">English</a> · <a href="#русский">Русский</a> · <a href="#architecture">Architecture</a> · <a href="#архитектура">Архитектура</a> · <a href="#installation">Installation</a> · <a href="#установка">Установка</a> · <a href="https://github.com/NikitaLozinsky/project-cards/releases">Releases</a></p>

## English

Keep one Markdown file per task. The agent writes acceptance criteria and prerequisites, and the CLI derives the queue and graph. Card fields and generated reports use Russian.

### Features

| Area | Available functionality |
|---|---|
| Planning | Stages, priorities, model recommendations and acceptance criteria |
| Queue | Status totals, reverse links and automatic unlocking |
| Graph | Mermaid, JSON and cycle detection |

### Example

> Use project-cards to plan CSV import. Split parsing and validation into separate cards. Stop after planning.

### Architecture

```mermaid
flowchart LR
  A["Stages and cards"]:::entry --> B["cards.py refresh"]:::runtime
  B --> C["tasks/README.md"]:::store
  B --> D["tasks/graph"]:::store
  classDef entry fill:#23434c,stroke:#73b1c4,color:#fff
  classDef store fill:#275343,stroke:#84bf9e,color:#fff
  classDef runtime fill:#704827,stroke:#deb175,color:#fff
```

### Installation

For agents that read ~/.agents/skills, run in PowerShell with Git installed. Use the first command for a new installation and the second for updates.

```powershell
git clone https://github.com/NikitaLozinsky/project-cards.git "$HOME/.agents/skills/project-cards"
git -C "$HOME/.agents/skills/project-cards" pull --ff-only
```

Start a new agent session in your target project and use the example above. For manual use, run the following from the skill directory in a fresh target folder.

```powershell
$demo = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
New-Item -ItemType Directory $demo
python scripts/cards.py init $demo --name "CSV" --goal "CSV import"
python scripts/cards.py refresh $demo
python scripts/cards.py check $demo
```

Add a stage and a card using the [templates](SKILL.md), then repeat refresh and check.

### Source, verification and history

No build step. Run offline checks from the cloned directory with Python 3.10+ and its standard library.

```powershell
python scripts/check_docs.py
python scripts/test_cards.py
```

The test creates a temporary project and checks dependency cycles, reverse links, unlocking and overwrite protection. [Change history](https://github.com/NikitaLozinsky/project-cards/commits/main/)

[Back to top](#top) · [Русский](#русский)

## Русский

Храните каждую задачу в отдельном Markdown-файле. Агент описывает приёмку и предпосылки, а генератор собирает очередь и граф.

### Возможности

| Область | Что доступно |
|---|---|
| Планирование | Этапы, приоритеты, рекомендации моделей и приёмка |
| Очередь | Сводка статусов, обратные ссылки и разблокировка задач |
| Граф | Mermaid, JSON и поиск циклов |

### Пример

> По project-cards составь план импорта CSV. Раздели чтение файла и проверку данных на две карточки. Ограничься планированием.

### Архитектура

```mermaid
flowchart LR
  A["Этапы и карточки"]:::entry --> B["cards.py refresh"]:::runtime
  B --> C["tasks/README.md"]:::store
  B --> D["tasks/graph"]:::store
  classDef entry fill:#23434c,stroke:#73b1c4,color:#fff
  classDef store fill:#275343,stroke:#84bf9e,color:#fff
  classDef runtime fill:#704827,stroke:#deb175,color:#fff
```

### Установка

Для агентов с поддержкой ~/.agents/skills выполните команды в PowerShell с установленным Git. Первая команда устанавливает навык, вторая обновляет его.

```powershell
git clone https://github.com/NikitaLozinsky/project-cards.git "$HOME/.agents/skills/project-cards"
git -C "$HOME/.agents/skills/project-cards" pull --ff-only
```

Откройте новую сессию агента в целевом проекте и используйте пример выше. Для ручной работы запустите команды из каталога навыка. Они создадут новый демонстрационный проект.

```powershell
$demo = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
New-Item -ItemType Directory $demo
python scripts/cards.py init $demo --name "CSV" --goal "CSV import"
python scripts/cards.py refresh $demo
python scripts/cards.py check $demo
```

Добавьте этап и карточку по [шаблонам](SKILL.md), затем повторите refresh и check.

### Исходники, проверка и история

Сборка не требуется. Запускайте автономные проверки из каталога навыка с Python 3.10+ и стандартной библиотекой.

```powershell
python scripts/check_docs.py
python scripts/test_cards.py
```

Тест создаёт временный проект и проверяет циклы, обратные ссылки, разблокировку и защиту от перезаписи. [История изменений](https://github.com/NikitaLozinsky/project-cards/commits/main/)

[К началу](#top) · [English](#english)

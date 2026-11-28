# Игры разума (Python)

[![hexlet-check](https://github.com/Julia888-M/devops-engineer-from-scratch-project-49/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/Julia888-M/devops-engineer-from-scratch-project-49/actions)

**«Игры разума»** — набор из пяти консольных игр для тренировки логики и математического мышления. В каждой игре задаётся три вопроса подряд: три правильных ответа приносят победу, а любая ошибка завершает игру.

Учебный проект Хекслета: [DevOps-инженер с нуля](https://ru.hexlet.io/programs/devops-engineer-from-scratch)

## Стек

- Python 3.14+
- Менеджер пакетов и окружений: `uv`
- Линтер: `ruff`

## Минимальные требования

- Python `>= 3.14`
- Менеджер пакетов `uv`
- Утилита `make`

## Установка

```bash
git clone https://github.com/Julia888-M/devops-engineer-from-scratch-project-49.git
cd devops-engineer-from-scratch-project-49
make install
make build
make package-install
```

## Использование

После установки пакета игры запускаются из любой директории терминала:

- `brain-even` — определение чётного числа
- `brain-calc` — вычисление арифметических выражений
- `brain-gcd` — поиск наибольшего общего делителя (НОД)
- `brain-progression` — поиск пропущенного числа в арифметической прогрессии
- `brain-prime` — определение простого числа

### Демонстрация работы (Asciinema)

#### 1. Игра «Проверка на чётность» (`brain-even`)
[![asciicast](https://asciinema.org/a/4FDe8TBIQCAzAdwj.svg)](https://asciinema.org/a/4FDe8TBIQCAzAdwj)

#### 2. Игра «Калькулятор» (`brain-calc`)
[![asciicast](https://asciinema.org/a/L09NnY8UpFfO9zQh.svg)](https://asciinema.org/a/L09NnY8UpFfO9zQh)

#### 3. Игра «НОД» (`brain-gcd`)
[![asciicast](https://asciinema.org/a/FZNJhmmtwldyz0Bd.svg)](https://asciinema.org/a/FZNJhmmtwldyz0Bd)

#### 4. Игра «Арифметическая прогрессия» (`brain-progression`)
[![asciicast](https://asciinema.org/a/5zxtu9EBuRgSbkNb.svg)](https://asciinema.org/a/5zxtu9EBuRgSbkNb)

#### 5. Игра «Простое ли число?» (`brain-prime`)
[![asciicast](https://asciinema.org/a/S1I5bFalB4eh5FCw.svg)](https://asciinema.org/a/S1I5bFalB4eh5FCw)

---

<details>
<summary>Автоматические тесты Хекслета</summary>

Тесты запускаются на каждый коммит. За запуск отвечает файл `.github/workflows/hexlet-check.yml` — не удаляйте и не переименовывайте ни его, ни репозиторий.

</details>

## О Хекслете

[Хекслет](https://ru.hexlet.io/) — школа программирования: авторские программы обучения с практикой, поддержкой наставников и реальными проектами, которые остаются в резюме. Этот репозиторий — один из таких проектов.

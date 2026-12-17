# API Контракт: Учет заданий (Events API)

Базовый URL: `http://localhost:3000`


## Модель данных `Event`

* `id` (`integer`) — уникальный идентификатор задания (генерируется БД)
* `title` (`string`) — название или тема задания
* `subject` (`string`) — название дисциплины
* `type` (`integer`) — тип работы (`0` — домашняя работа, `1` — лабораторная работа)
* `dueAt` (`string`) — срок сдачи в формате `YYYY-MM-DD`
* `status` (`integer`) — статус (`1` — проверено, `2` — сдано, `3` — выдано, `5` — удалено)


## Маршруты (Endpoints)

### 1. Получить список всех заданий
* **Метод и путь:** `GET /events`
* **Ожидаемый статус:** `200 OK`
* **Пример ответа:**
```json
[
    {
        "id": 1,
        "title": "Aura Farming lab",
        "subject": "Aura Farmeducation",
        "type": 1,
        "dueAt": "2026-12-16",
        "status": 3
    },
    {
        "id": 2,
        "title": "Playing Chickengun",
        "subject": "Basics of Chickengun",
        "type": 0,
        "dueAt": "2026-07-12",
        "status": 1
    },
    {
        "id": 3,
        "title": "Vibecoding",
        "subject": "Vibecoding lifestyle",
        "type": 1,
        "dueAt": "2026-10-27",
        "status": 2
    }
]
```

### 2. Получить одно задание по ID
* **Метод и путь:** `GET /events/{id}`
* **Ожидаемый статус:** `200 OK` (если задание не найдено — `404 Not Found`)
* **Пример ответа (`GET /events/1`):**
```json
{
  "id": 1,
  "title": "Aura Farming lab",
  "subject": "Aura Farmeducation",
  "type": 1,
  "dueAt": "2026-12-16",
  "status": 3
}
```

### 3. Добавить новое задание
* **Метод и путь:** `POST /events`
* **Тело запроса (Request Body):**
```json
{
  "title": "VERY IMPORTANT TASK",
  "subject": "SO IMPORTANT TASKS BRO",
  "type": 0,
  "dueAt": "2026-12-17",
  "status": 3
}
```
* **Ожидаемый статус:** `201 Created`
* **Пример ответа:**
```json
{
  "id": 4,
  "title": "VERY IMPORTANT TASK",
  "subject": "SO IMPORTANT TASKS BRO",
  "type": 0,
  "dueAt": "2026-12-17",
  "status": 3
}
```

### 4. Частично обновить данные задания
* **Метод и путь:** `PATCH /events/{id}`
* **Тело запроса (Request Body):**
```json
{
  "status": 2
}
```
* **Ожидаемый статус:** `200 OK` (если задание не найдено — `404 Not Found`)
* **Пример ответа (`PATCH /events/3`):**
```json
{
  "id": 3,
  "title": "Vibecoding",
  "subject": "Vibecoding lifestyle",
  "type": 1,
  "dueAt": "2026-10-27",
  "status": 2
}
```

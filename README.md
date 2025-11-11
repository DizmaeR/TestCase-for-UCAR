# Incident API

## Запуск

### Через Docker 

```bash
# Собрать и запустить контейнеры
docker-compose up --build
```

### Способ 2: Через Uvicorn (для разработки)

```bash
# Установить зависимости
pip install -r requirements.txt

# Запустить сервер
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

API будет доступен по: http://localhost:8000

Swagger UI: http://localhost:8000/docs
## Эндпоинты

### Создать инцидент
```http
POST /incident/
Content-Type: application/json

{
  "description": "Сервер не отвечает на запросы",
  "reporter": "operator"
}
```

**Ответ:**
```json
{
  "id": 1,
  "description": "Сервер не отвечает на запросы",
  "reporter": "operator",
  "status": "PENDING",
  "created_at": "2025-11-12T10:00:00Z",
  "updated_at": "2025-11-12T10:00:00Z"
}
```

### Получить список инцидентов (с фильтром)
```http
GET /incident/all?filter_status=CONFIRMED
```

**Ответ:**
```json
[
  {
    "id": 2,
    "description": "Ошибка в API авторизации",
    "reporter": "monitoring",
    "status": "CONFIRMED",
    "created_at": "2025-11-11T15:30:00Z",
    "updated_at": "2025-11-11T16:00:00Z"
  }
]
```

### Изменить статус инцидента
```http
POST /incident/change_status?incident_id=1&new_status=COMPLETED
```
**Ответ:**
```json
{
  "id": 1,
  "description": "Сервер не отвечает на запросы",
  "reporter": "operator",
  "status": "COMPLETED",
  "created_at": "2025-11-12T10:00:00Z",
  "updated_at": "2025-11-12T10:00:00Z"
}
```

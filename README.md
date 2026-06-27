# Task Service API

Simple FastAPI service for managing agent tasks.

Features:

- Create Task
- Get Task By ID
- Update Task Status
- List Tasks for Agent

Persistence is implemented using an in-memory dictionary.

No database is created or required for this project.


---

## Requirements

Python 3.9+

---

## Installation

Clone repository

```bash
git clone <repo-url>

cd task-service
```


Create virtual environment


Linux/Mac

```bash
python3 -m venv venv
source venv/bin/activate
```


Windows

```bash
python -m venv venv

venv\Scripts\activate
```



Install dependencies


```bash
pip install -r requirements.txt
```



---

## Running the application


```bash
uvicorn app:app --reload
```



Server starts at


```bash
http://localhost:8000
```



Swagger documentation


```bash
http://localhost:8000/docs
```



Alternative API docs


```bash
http://localhost:8000/redoc
```




---

## API Endpoints


### Create Task


POST `/tasks`



Request


```json
{
  "agent_id":"agent-1",
  "description":"Analyze network logs"
}
```



Response


```json
{
  "id":"7a4f...",
  "agent_id":"agent-1",
  "description":"Analyze network logs",
  "status":"PENDING"
}
```



---

### Get Task


GET


```bash
/tasks/{id}
```



Example


```bash
curl http://localhost:8000/tasks/<task_id>
```



---

### Update Status


PATCH


```bash
/tasks/{id}/status
```




Request


```json
{
  "status":"COMPLETED"
}
```




---

### List Tasks for Agent



GET


```bash
/agents/agent-1/tasks
```




Example response


```json
[
  {
    "id":"123",
    "agent_id":"agent-1",
    "description":"Analyze logs",
    "status":"COMPLETED"
  }
]
```


---

## Error Handling


Task not found


Response


```json
{
   "detail":"Task not found"
}
```



HTTP Status Code


```text
404 Not Found
```


---

## Assumptions


* Task IDs are generated using UUID4.
* Newly created tasks default to `PENDING`.
* Data is stored only in memory and is lost when the service restarts.
* No authentication is implemented.
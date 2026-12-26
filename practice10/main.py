from fastapi import FastAPI, HTTPException
import uvicorn
from datetime import date
import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "events.json"

DEFAULT_TASKS = [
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

def save_tasks(tasks_list: list):
    DATA_FILE.write_text(
        json.dumps(tasks_list, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

def load_tasks():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    initial = [item.copy() for item in DEFAULT_TASKS]
    save_tasks(initial)
    return initial

tasks = load_tasks()

app = FastAPI(title="Homework")


@app.get("/events")
def events():
    return {"items": tasks}

@app.get("/events/{event_id}")
def events_by_id(event_id: int):
    for task in tasks:
        if task["id"] == event_id:
            return task
    raise HTTPException(status_code=404, detail="Event not found")


@app.post("/events", status_code=201)
def create_event(data: dict):
    title = data.get("title")
    subject = data.get("subject")
    event_type = data.get("type")
    due_at = data.get("dueAt")

    if not isinstance(title, str) or not title.strip():
        raise HTTPException(status_code=400, detail="task title error")
    if not isinstance(subject, str) or not subject.strip():
        raise HTTPException(status_code=400, detail="task subject error")

    if type(event_type) is not int or event_type not in (0, 1):
        raise HTTPException(status_code=400, detail="task event type error")

    if not isinstance(due_at, str):
        raise HTTPException(status_code=400, detail="task due_at error")

    try:
        date.fromisoformat(due_at)
    except ValueError:
        raise HTTPException(status_code=400, detail="wrong date format")


    new_event = {
        "id": max((t["id"] for t in tasks), default=0) + 1,
        "title": title.strip(),
        "subject": subject.strip(),
        "type": event_type,
        "dueAt": due_at,
        "status": "open",
    }

    tasks.append(new_event)
    save_tasks(tasks)
    return new_event


@app.patch("/events/{event_id}")
def change_event(event_id: int, data: dict):
    for task in tasks:
        if task["id"] == event_id:
            if "dueAt" not in data and "status" not in data:
                raise HTTPException(status_code=400, detail="Nothing to update")
            
            if "dueAt" in data:
                try:
                    date.fromisoformat(data["dueAt"])
                except (ValueError, TypeError):
                    raise HTTPException(status_code=400, detail="wrong date format")
                
                task["dueAt"] = data["dueAt"]
            
            if "status" in data:
                if data["status"] not in ("open", "done"):
                    raise HTTPException(status_code=400, detail="wrong status value")
                
                task["status"] = data["status"]

            save_tasks(tasks)
            return task

    raise HTTPException(status_code=404, detail="Event not found")


if __name__ == "__main__":
    uvicorn.run(app, port=3000)
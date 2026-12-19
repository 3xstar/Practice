from fastapi import FastAPI, HTTPException
import uvicorn
from datetime import date

app = FastAPI(title="Homework")
tasks = [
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
    return new_event

if __name__ == "__main__":
    uvicorn.run(app, port=3000)

    
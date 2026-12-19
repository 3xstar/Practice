from fastapi import FastAPI, HTTPException
import uvicorn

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


if __name__ == "__main__":
    uvicorn.run(app, port=3000)

    
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class TaskCreate(BaseModel):
      title: str
      completed: bool = False


tasks = [
      {
    "id": 1,
    "title": "Study",
    "completed": False
    },
    {
    "id": 2,
    "title": "Watch Movie",
    "completed": False
    },
    {
    "id": 3,
    "title": "Play Soccer",
    "completed": False
    }
]

@app.get('/')
def root():
    return {"message" : "Hello World"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get('/tasks')
def show_tasks():
      return tasks

@app.get("/tasks/{task_id}")
def get_tasks(task_id : int ):
      
        for task in tasks :
            if task["id"] == task_id :
                  return task
        
        raise HTTPException(status_code=404, detail="Task not found")
            

@app.post("/tasks")
def create_task(task : TaskCreate):
    new_id = len(tasks) + 1

    new_task = {
        "id" : new_id,
        "title" : task.title,
        "completed" : task.completed
    }
    tasks.append(new_task)
    return new_task

@app.put("/tasks/{task_id}")
def update_task(task_id : int , updated_task : TaskCreate):
        for t in tasks:
            if t['id'] == task_id:
                t['title'] = updated_task.title
                t['completed'] = updated_task.completed
                return t 
            
        raise HTTPException(status_code=404, detail="Task not found")


@app.delete("/tasks/{task_id}")
def delete_task(task_id : int):
    for index , task in enumerate(tasks):
        if task_id == task['id']:
            deleted_task = task
            tasks.pop(index)
            return deleted_task
    raise HTTPException(status_code=404, detail="Task not found")

        
                  
    
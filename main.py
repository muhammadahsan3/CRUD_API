from fastapi import FastAPI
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

@app.get('/health')
def health():
        return { "Status : healthy"}

@app.get('/tasks')
def get_tasks():
      return tasks

@app.get("/tasks/{task_id}")
def get_tasks(task_id : int ):
      
        for task in tasks :
            if task["id"] == task_id :
                  return task
        
        

        return {"message": "Task not found"}
            

@app.post("/tasks")
def create_task(task : TaskCreate):
    id = len(tasks) + 1

    new_task = {
        "id" : id,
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
        return {'message' : 'Task not Found'}


@app.delete("/tasks/{task_id}")
def delete_task(task_id : int):
    for index , task in enumerate(tasks):
        if task_id == task['id']:
            deleted_task = task
            tasks.pop(index)
            return deleted_task
    return {'message' : 'Task not Found'}

        
                  
    
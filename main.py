from fastapi import FastAPI


app = FastAPI()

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
            

        
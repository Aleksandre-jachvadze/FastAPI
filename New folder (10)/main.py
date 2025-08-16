from fastapi import FastAPI

app = FastAPI()

@app.get("/age/")
def get_age(age: int):
    return {"message": f"Your age is {age}"}

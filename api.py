from fastapi import FastAPI

app=FastAPI()

@app.get("/home")
def welcome():
    return {"message": "Welcome to the FastAPI application!"}

@app.get("/users")
def user():
    return{
        "user_id":1,
        "name":"istin",
        "email" : "istin234@gmail.com"

    }

@app.get("/users/{user_id}"  )
def get_user(user_id:int):
    return   











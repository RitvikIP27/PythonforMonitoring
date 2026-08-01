
from fastapi import FastAPI
app=FastAPI(title="DevOps Monitoring API", description="API for monitoring system information", version="1.0.0")
@app.get("/hello")
def hello():# @ is a decoratro callign the fuction this api is calling get http method on the fuction
    return {"message": "Hello, World!"}
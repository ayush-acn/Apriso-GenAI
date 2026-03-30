from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import uvicorn
from controller import execute

app = FastAPI()


@app.get("/")
def read_root():
    content = {"message": "Hello, Local host home page!", "status": 200}
    return JSONResponse(status_code=200, content=content)

@app.post("/run-cursor")
async def run_cursor(request: Request):
    data = await request.json()
    print("Data received from client:")
    content = execute(data)     
    return JSONResponse(status_code=200, content=content)
    
# @app.post("/run-cursor")
# async def run_cursor(request: Request):
#     data = await request.json()
#     print(data)
#     content = {"message": "Run Cursor post is working...","data": data, "status": 200}
#     return JSONResponse(status_code=200, content=content)

@app.get("/run-cursor")
def get_cursor():
    content = {"message": "Run Cursor get is working...", "status": 200}
    return JSONResponse(status_code=200, content=content)


REQUEST_TIMEOUT_SEC = 15 * 60  # 15 minutes for long-running /run-cursor

if __name__ == "__main__":
    # uvicorn.run("server:app", host="localhost", port=8080, reload=True)
    uvicorn.run(
        "server:app",
        host="localhost",
        port=8080,
        timeout_keep_alive=REQUEST_TIMEOUT_SEC,
    )

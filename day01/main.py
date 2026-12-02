from fastapi import FastAPI, Path, Query
import uvicorn

app = FastAPI()


@app.get("/")
def load_root() -> dict[str, str]:
    return {"message": "FastAPI 30-Day Challenge — Day 1", "status": "ok"}


@app.get("/health")
def load_health() -> dict[str, str]:
    return {"status": "healthy", "version": "1.0.0"}


@app.get("/hello/{name}")
def load_name(name : str = Path(min_length=1, max_length=50)) -> dict[str, str]:
    return {"message": f"Hello, {name}"}

@app.get("/greet")
def load_greeting(
    name: str = Query(default="World", min_length=1, max_length=50),
    language: str = Query(default="en",  pattern="^(en|ur)$")
) -> dict[str, str]:
    greeting = "Assalam-o-Alaikum" if language == "ur" else "Hello"
    response = {"message": f"{greeting}, {name}"}
    return response

    

@app.get("/square/{number}")
def get_square(number: int = Path(ge=1, le=1000)) -> dict[str, int]:
    square = number**2
    return {"number":   number, "square": square}


@app.get("/info")
def get_info() -> dict:
    response =  {"app": "Day 1 API",
"version": "1.0.0", "endpoints": ["/", "/health", "/hello/{name}", "/greet",
"/square/{number}", "/info"]}
    return response

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True, port=8000)

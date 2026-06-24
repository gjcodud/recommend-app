from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class UserInput(BaseModel):
    grade: str
    interest: str
    level: str

@app.post("/recommend")
def recommend(data: UserInput):

    if data.interest == "AI":

        if data.level == "초급":
            result = [
                "AI수학"
            ]

        else:
            result = [
                "텍스트마이닝",
                "기계학습"
            ]

    elif data.interest == "디자인":

        result = [
            "그래픽디자인",
            "UX/UI디자인"
        ]

    else:

        result = [
            "객체지향프로그래밍",
            "데이터베이스"
        ]

    return {
        "recommendation": result
    }
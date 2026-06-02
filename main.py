from pathlib import Path
import json

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


app = FastAPI()

DATA_FILE = Path(__file__).parent / "courses.json"


class Course(BaseModel):
    course_name: str = Field(..., min_length=1)
    year: str = Field(..., min_length=4, max_length=4)
    semester: str = Field(..., min_length=1)
    grade: str = Field(..., min_length=1)


def load_courses():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise HTTPException(
                status_code=500,
                detail="courses.json 파일은 list 형태여야 합니다."
            )

        return data

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        raise HTTPException(
            status_code=500,
            detail="courses.json 파일의 JSON 형식이 올바르지 않습니다."
        )


def save_courses(courses):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(courses, file, ensure_ascii=False, indent=2)


@app.get("/")
def root():
    return {
        "message": "Course Records API"
    }


@app.get("/courses")
def get_courses():
    courses = load_courses()
    return courses


@app.post("/courses", status_code=201)
def add_course(course: Course):
    courses = load_courses()

    new_course = course.model_dump()
    courses.append(new_course)

    save_courses(courses)

    return {
        "message": "course added successfully",
        "course": new_course
    }
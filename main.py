from pathlib import Path
import json
from json import JSONDecodeError
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "courses.json"

app = FastAPI(title="Course Records API")


class Course(BaseModel):
    course_name: str = Field(..., min_length=1, description="과목명")
    year: str = Field(..., pattern=r"^\d{4}$", description="이수연도, 예: 2026")
    semester: Literal["1", "2"] = Field(..., description="이수학기: 1 또는 2")
    grade: str = Field(..., min_length=1, description="성적, 예: A+")


def ensure_data_file() -> None:
    if not DATA_FILE.exists():
        DATA_FILE.write_text("[]", encoding="utf-8")


def read_courses() -> list[dict]:
    ensure_data_file()

    try:
        with DATA_FILE.open("r", encoding="utf-8") as f:
            data = json.load(f)
    except JSONDecodeError:
        raise HTTPException(
            status_code=500,
            detail="courses.json 파일의 JSON 형식이 올바르지 않습니다."
        )

    if not isinstance(data, list):
        raise HTTPException(
            status_code=500,
            detail="courses.json 파일의 최상위 구조는 list여야 합니다."
        )

    return data


def write_courses(courses: list[dict]) -> None:
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(courses, f, ensure_ascii=False, indent=2)


@app.get("/")
def root():
    return {
        "message": "Course Records API",
        "endpoints": {
            "GET /courses": "전체 수강기록 조회",
            "POST /courses": "새 수강기록 추가",
            "GET /docs": "FastAPI 자동 문서"
        }
    }


@app.get("/courses")
def get_courses():
    return read_courses()


@app.post("/courses", status_code=201)
def add_course(course: Course):
    courses = read_courses()

    # Pydantic v2 uses model_dump(). This fallback also works if an older
    # Pydantic v1 environment is used accidentally outside Docker.
    if hasattr(course, "model_dump"):
        new_course = course.model_dump()
    else:
        new_course = course.dict()

    courses.append(new_course)
    write_courses(courses)

    return {
        "message": "수강기록이 추가되었습니다.",
        "added_course": new_course,
        "total_count": len(courses)
    }

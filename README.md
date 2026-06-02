# FastAPI Course Records Docker

오픈소스소프트웨어실습 실습 5 제출용 FastAPI + Docker 프로젝트입니다.

## 프로젝트 개요

기존 courses 과제를 FastAPI 단독 애플리케이션으로 구성하고, Docker 컨테이너로 실행할 수 있도록 만든 프로젝트입니다.


## 파일 구성

```text
.
├── main.py
├── courses.json
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .gitignore
└── README.md
```

## 로컬 또는 EC2 실행 방법

```bash
docker compose up -d --build
```

실행 상태 확인:

```bash
docker ps
```

브라우저 접속:

```text
http://EC2_PUBLIC_IP/courses
```

또는:

```text
http://EC2_PUBLIC_IP/docs
```

## API 엔드포인트

### GET /

서비스 안내 메시지를 반환합니다.

### GET /courses

전체 수강기록을 JSON list로 반환합니다.

### POST /courses

새 수강기록을 추가합니다.

요청 예시:

```json
{
  "course_name": "오픈소스소프트웨어실습",
  "year": "2026",
  "semester": "1",
  "grade": "A+"
}
```

- `docker compose up -d --build` 실행 장면
- `docker ps` 결과
- 브라우저에서 `http://EC2_PUBLIC_IP/courses` 또는 `/docs` 접속 장면
- FastAPI 서비스가 실제로 열리는 장면

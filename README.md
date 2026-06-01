# FastAPI Course Records Docker

오픈소스소프트웨어실습 실습 5 제출용 FastAPI + Docker 프로젝트입니다.

## 프로젝트 개요

기존 courses 과제를 FastAPI 단독 애플리케이션으로 구성하고, Docker 컨테이너로 실행할 수 있도록 만든 프로젝트입니다.

## 주요 조건 충족 여부

| 조건 | 반영 내용 |
|---|---|
| FastAPI 단독 실행 | Streamlit 없음 |
| Dockerfile 포함 | `Dockerfile` 포함 |
| docker compose 실행 | `docker-compose.yml` 포함 |
| 외부 접속 포트 80 | `80:8000` 포트 매핑 |
| 컨테이너 자동 재시작 | `restart: always` 적용 |
| 브라우저 확인 | `/courses` 또는 `/docs` 접속 가능 |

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

## EC2 배포 체크리스트

1. GitHub에서 새 저장소를 만든다.
2. 이 프로젝트 파일을 새 저장소에 push한다.
3. EC2에 접속한다.
4. 저장소를 clone한다.
5. 프로젝트 폴더로 이동한다.
6. 아래 명령어를 실행한다.

```bash
docker compose up -d --build
```

7. 컨테이너 상태를 확인한다.

```bash
docker ps
```

8. 브라우저에서 아래 주소로 접속한다.

```text
http://EC2_PUBLIC_IP/courses
```

## 데모 영상에 포함할 내용

- EC2 터미널 화면
- `docker compose up -d --build` 실행 장면
- `docker ps` 결과
- 브라우저에서 `http://EC2_PUBLIC_IP/courses` 또는 `/docs` 접속 장면
- FastAPI 서비스가 실제로 열리는 장면

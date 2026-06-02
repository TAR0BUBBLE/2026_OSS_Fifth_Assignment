# 2026 OSS Fifth Assignment - FastAPI Docker Deployment

## 📌 과제 개요

이 프로젝트는 기존 FastAPI 기반 `courses` API 애플리케이션을 Docker 환경에서 실행하고, AWS Learner Lab EC2 서버에 배포하기 위한 과제입니다.

이번 과제의 핵심 목표는 다음과 같습니다.

* FastAPI 애플리케이션을 Docker 이미지로 빌드
* Docker 컨테이너로 FastAPI 서버 실행
* EC2 환경에서 컨테이너 실행
* 외부 80번 포트를 통해 FastAPI 서비스 접속
* Docker 재시작 정책 `restart: always` 적용

<br>

## 🛠 사용 기술

* Python
* FastAPI
* Uvicorn
* Docker
* Docker Compose
* AWS EC2

<br>

## 📁 프로젝트 구조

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

<br>

## 🚀 주요 기능

### 1. 전체 강의 목록 조회

```http
GET /courses
```

저장된 강의 목록을 JSON 형식으로 조회합니다.

<br>

### 2. 강의 추가

```http
POST /courses
```

새로운 강의 정보를 추가합니다.

<br>

### 3. FastAPI Swagger 문서 확인

```http
GET /docs
```

FastAPI에서 자동 생성되는 API 문서 페이지를 확인할 수 있습니다.

<br>

## 🐳 Docker 실행 방법

### 1. Docker 이미지 빌드 및 컨테이너 실행

```bash
docker compose up -d --build
```

<br>

### 2. 실행 중인 컨테이너 확인

```bash
docker ps
```

컨테이너가 정상적으로 실행되면 `fastapi-courses` 컨테이너가 실행 중인 것을 확인할 수 있습니다.

<br>

### 3. 서비스 접속

로컬 환경에서는 다음 주소로 접속할 수 있습니다.

```text
http://localhost/courses
```

또는 FastAPI 문서 페이지에 접속할 수 있습니다.

```text
http://localhost/docs
```

<br>

## 🌐 EC2 배포 방법

AWS Learner Lab EC2 환경에서 프로젝트를 clone한 뒤 다음 명령어를 실행합니다.

```bash
sudo docker compose up -d --build
```

<br>

실행 상태는 다음 명령어로 확인합니다.

```bash
sudo docker ps
```

<br>

EC2 외부 접속은 80번 포트를 사용합니다.

```text
http://EC2_PUBLIC_IP/courses
```

또는

```text
http://EC2_PUBLIC_IP/docs
```

<br>

## ⚙️ Docker 설정

### Dockerfile

이 프로젝트의 `Dockerfile`은 Python 3.12 기반 이미지를 사용하여 FastAPI 애플리케이션을 실행합니다.

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

<br>

### docker-compose.yml

`docker-compose.yml`에서는 외부 80번 포트를 컨테이너 내부 8000번 포트와 연결합니다.

```yaml
services:
  app:
    build: .
    container_name: fastapi-courses
    ports:
      - "80:8000"
    restart: always
```

<br>

## 🔁 재시작 정책

본 프로젝트는 Docker Compose에서 다음 설정을 사용합니다.

```yaml
restart: always
```

이를 통해 EC2 인스턴스가 재시작되거나 컨테이너가 중단되더라도 Docker 컨테이너가 자동으로 다시 실행되도록 설정했습니다.

<br>

## ✅ 실행 확인

브라우저에서 다음 주소 중 하나에 접속하여 FastAPI 서비스가 정상적으로 열리는지 확인할 수 있습니다.

```text
http://EC2_PUBLIC_IP/courses
```

```text
http://EC2_PUBLIC_IP/docs
```

또한 EC2 터미널에서 다음 명령어를 통해 컨테이너 실행 상태를 확인할 수 있습니다.

```bash
sudo docker ps
```

<br>

## 📌 과제 조건 충족 사항

* FastAPI 단독 애플리케이션 사용
* Dockerfile 작성
* docker-compose.yml 작성
* Docker 컨테이너 실행
* EC2 환경에서 배포
* 외부 접속 포트 80번 사용
* `restart: always` 재시작 정책 적용
* 브라우저에서 FastAPI 서비스 접속 확인 가능

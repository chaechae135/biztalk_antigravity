import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from backend.routers import convert

app = FastAPI(
    title="업무 말투 변환기 API",
    description="Upstage Solar-Pro3 기반 비즈니스 어조 변환 서비스",
    version="1.0.0"
)

# CORS 설정 (프론트엔드 통신 허용)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health Check 엔드포인트
@app.get("/health")
async def health_check():
    return {"status": "ok"}

# API 라우터 포함 (/api/convert)
app.include_router(convert.router, prefix="/api")

# 프론트엔드 정적 파일 서비스 (frontend 디렉토리)
frontend_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend")

if os.path.exists(frontend_path):
    app.mount("/static", StaticFiles(directory=frontend_path), name="static")

@app.get("/")
async def read_index():
    index_file = os.path.join(frontend_path, "index.html")
    if os.path.exists(index_file):
        return FileResponse(index_file)
    return JSONResponse(
        status_code=200,
        content={"message": "업무 말투 변환기 API 서버가 구동 중입니다. (index.html 준비 중)"}
    )

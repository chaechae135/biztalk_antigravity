# AGENTS.md — 업무 말투 변환기 (biztalk_antigravity) 개발 지침서

본 문서는 **업무 말투 변환기 (`biztalk_antigravity`)** 프로젝트를 진행할 때 Antigravity AI 에이전트 및 개발자가 지켜야 할 프로젝트 개요, 바이브 코딩 원칙, 기술 스택, 시스템 지침 및 완료 기준을 정의합니다.

---

## 1. 프로젝트 개요 (Project Overview)

- **프로젝트명**: 업무 말투 변환기 (`biztalk_antigravity`)
- **목적**: 사용자가 입력한 자유로운 문장을 상대방(수신 대상)에 적합한 격식 있고 정중한 비즈니스 언어로 자동 변환하는 AI 웹 서비스
- **대상 독자 및 형태**: 바이브 코딩(Vibe Coding) 입문 개발자 대상 One Day 실습 프로젝트
- **수신 대상 4종 (`target_audience`)**:
  1. `boss`: 상사 / 임원 (격식 있고 공손한 경어체)
  2. `colleague`: 타팀 동료 (정중하고 협조적인 업무 어조)
  3. `client`: 고객 / 외부 (친절하고 신뢰감 있는 서비스 어조)
  4. `team`: 팀 내 동료 (간결하고 실무적인 어조)

---

## 2. 바이브 코딩 3원칙 (Core Vibe Coding Principles)

AI 에이전트는 코드 작성 및 작업 진행 시 아래 3원칙을 반드시 준수합니다.

### 원칙 1. 완료 기준을 먼저 정의하라
- PRD 문서에 명시된 **[완료 체크리스트]** 항목을 최우선으로 구현합니다.
- 사용자가 요구하지 않은 임의 기능(회원가입, DB 연동, 이력 저장 등)을 자율적으로 확장하거나 추가하지 않습니다.

### 원칙 2. 조사 먼저, 구현 나중
- 새로운 패키지 설치나 외부 API(Upstage Solar-Pro3 등) 연동 시 연동 방식, 라이브러리 버전 compatibility를 먼저 확인 및 검증합니다.
- 사용자와 연동 방식을 먼저 확인한 뒤 실제 코드를 작성합니다.

### 원칙 3. 버그는 분석 먼저, 수정 나중
- 오류 발생 시 원인이 무엇인지 먼저 분석하여 사용자에게 설명합니다.
- 섣불리 코드를 변경하거나 임의 땜빵(try-catch 남발, 유닛테스트 임의 삭제 등) 처리를 하지 않습니다.

---

## 3. 기술 스택 (Tech Stack)

| 영역 | 기술 / 라이브러리 | 상세 비고 |
|------|-------------------|-----------|
| **Frontend** | HTML5, Vanilla CSS3, JavaScript (ES6+) | 프레임워크 사용 안 함 |
| **Backend** | Python 3.11+, FastAPI, Uvicorn | RESTful API 서버, CORS 설정 필수 |
| **AI Layer** | LangChain, `langchain-upstage` | Upstage Solar-Pro3 LLM 연동 |
| **Environment** | `python-dotenv` | `.env` 통한 API 키 보안 관리 |
| **Deployment** | Git / GitHub, Vercel | 백엔드 및 프론트엔드 배포 |

---

## 4. 권장 프로젝트 디렉토리 구조

```
biztalk_antigravity/
├── backend/
│   ├── main.py                 # FastAPI 앱 엔트리포인트 & CORS & Static 라우팅
│   ├── routers/
│   │   └── convert.py          # /api/convert 라우터
│   ├── services/
│   │   └── tone_converter.py   # LangChain + Solar-Pro3 변환 비즈니스 로직
│   ├── prompts/
│   │   └── templates.py        # 수신 대상별 프롬프트 템플릿
│   ├── models/
│   │   └── schemas.py          # Pydantic 요청/응답 데이터 스키마
│   └── requirements.txt        # 명시적 패키지 의존성 목록
│
├── frontend/
│   ├── index.html              # UI 화면 메인
│   ├── css/
│   │   └── style.css           # 스타일시트
│   └── js/
│       └── app.js              # API 호출 및 DOM 연동 스크립트
├── .agents/
│   └── mcp_config.json
├── .env                        # UPSTAGE_API_KEY 보안 키 (git 추적 금지)
├── .gitignore                  # .env, venv 등 보안/임시 파일 제외
├── AGENTS.md                   # 프로젝트 에이전트 지침서 (본 문서)
├── PRD_업무말투변환기.md       # 상세 명세서 및 체크리스트
└── 개요서_업무말투변환기.md    # 프로젝트 배경 및 기획서
```

---

## 5. Antigravity 에이전트 행동 지침 (Agent Operating Rules)

1. **보안 및 민감 정보 보호**:
   - `.env` 파일의 내용(API Key 등)을 절대 채팅창이나 로그에 출력하거나 무단 수정하지 않습니다.
   - `.env`가 `.gitignore`에 등록되어 있는지 반드시 확인합니다.

2. **계획-실행-검증 (Plan → Build → Verify)**:
   - 5단계 이상이거나 다중 파일 변경 시 작업 전 계획을 먼저 제안합니다.
   - 코드 구현 후 반드시 서버 기동 테스트 및 기능 동작 검증(Verify)을 수행합니다.

3. **절대 금지 사항 (Never Do)**:
   - `git push --force`, `git reset --hard` 등 히스토리 파괴 명령 금지
   - `.env` 및 자격 증명 파일 무단 출력/수정 금지
   - 명시적 확인 없는 자동 git commit/push 금지

4. **소통 방식**:
   - 모든 답변과 설명은 **한국어**로 명확하게 작성합니다.
   - 전문 IT 용어는 통용되는 표현을 사용하고 필요시 영문을 병기합니다.

---

## 6. 완료 기준 체크리스트 (Definition of Done)

### 1) 백엔드
- [x] FastAPI 서버 정상 동작 (`uvicorn main:app`)
- [x] Health Check 엔드포인트 (`GET /health`) 구현
- [x] 말투 변환 엔드포인트 (`POST /api/convert`) 구현
- [x] Upstage Solar-Pro3 API 정상 호출 및 4가지 대상별 프롬프트 적용
- [x] CORS Middleware 적용
- [x] Swagger UI (`/docs`) 접속 가능

### 2) 프론트엔드
- [ ] 원문 입력 텍스트 영역 및 4종 수신 대상 선택 UI 구현
- [ ] [변환하기] 클릭 시 로딩 스피너/표시 및 API 연동
- [ ] 변환 완료 결과 표시 및 [복사하기] 클립보드 기능 제공

### 3) 배포 및 관리
- [x] `.gitignore`에 `.env` 및 `venv/` 포함
- [ ] GitHub 레포지토리 업로드 및 Vercel 배포 완료

---
## 7. 실행 및 테스트 (Running & Testing)

### 7.1. 환경 설정
```bash
# uv를 사용한 가상환경 생성 및 의존성 설치
uv venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r backend/requirements.txt
```

### 7.2. 백엔드 실행
```bash
cd backend
uvicorn main:app --reload --port 8000
```

### 7.3. 프론트엔드 확인
- `frontend/index.html`은 `http://localhost:8000` 으로 확인합니다. 
```

## 8. 보안 및 금지 사항 (Security & Restrictions)

- **API 키 보호**: `.env` 파일에 저장된 `UPSTAGE_API_KEY` 등이 코드에 노출되거나 커밋되지 않도록 주의합니다.
- **Git 조작**: `~/.gemini/GEMINI.md`에 명시된 Git 관련 금지 작업(강제 푸시, 히스토리 파괴 등)을 절대 수행하지 않습니다.
- **응답 언어**: 모든 설명과 주석은 **한국어**로 작성합니다.
```

### 9. @PRD_업무말투변환기.md 문서와 AGENTS.md 문서 항상 최신화 하기
* 모든 변경사항이 발생하면 (예를 들어 기능이나 요구사항이 변경 되거나, 화면명세가 변경되거나, Source Code가 변경 되거나 라이브러리 버전이 변경되면) 관련된 markdown 문서들도 반드시 업데이트 합니다. 
* 구현이 완료된 사항들은 `@PRD_업무말투변환기.md\2. 완료 체크리스트`에 모두 체크표시를 해서 완료 되었음을 반드시 표시하세요.
* `@PRD_업무말투변환기.md\8. 단계별 구현 순서` 에서도 단계별로 구현이 완료되면 체크표시를 해서 완료 되었음을 반드시 표시하세요.
```

### 10. 단계별 Plan 마크다운 문서를 작성하고 항상 요약해서 알려주기
* 단계별로 작성된 Plan 마크다운 문서의 링크와 함께 화면상에 요약해서 알려주세요.
```
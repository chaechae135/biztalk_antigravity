import os
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_upstage import ChatUpstage
from backend.prompts.templates import PROMPTS

# 환경 변수 (.env) 로드
load_dotenv()

def convert_tone(text: str, target_audience: str) -> str:
    """
    입력된 text를 target_audience 어조로 변환합니다.
    """
    if target_audience not in PROMPTS:
        raise ValueError(f"지원하지 않는 수신 대상입니다: {target_audience}")

    system_prompt = PROMPTS[target_audience]

    # LangChain ChatPromptTemplate 구성
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{text}")
    ])

    # Upstage Solar-Pro3 LLM 객체 생성
    llm = ChatUpstage(model="solar-pro3")

    # Chain 연결 및 실행
    chain = prompt | llm
    response = chain.invoke({"text": text})

    return str(response.content).strip()

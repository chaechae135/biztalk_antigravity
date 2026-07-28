document.addEventListener("DOMContentLoaded", () => {
    // DOM Elements
    const targetGrid = document.getElementById("targetGrid");
    const targetBtns = document.querySelectorAll(".target-btn");
    const inputText = document.getElementById("inputText");
    const outputText = document.getElementById("outputText");
    const convertBtn = document.getElementById("convertBtn");
    const loadingSpinner = document.getElementById("loadingSpinner");
    const btnText = convertBtn.querySelector(".btn-text");
    const copyBtn = document.getElementById("copyBtn");
    const charCount = document.getElementById("charCount");
    const toast = document.getElementById("toast");

    let selectedTarget = "boss"; // 기본 선택값

    // 1. 수신 대상 선택 토글 이벤트
    targetBtns.forEach(btn => {
        btn.addEventListener("click", () => {
            targetBtns.forEach(b => b.classList.remove("active"));
            btn.classList.add("active");
            selectedTarget = btn.dataset.target;
        });
    });

    // 2. 글자 수 카운트
    inputText.addEventListener("input", () => {
        charCount.textContent = inputText.value.length;
    });

    // 3. 변환 API 호출 함수
    async function convertTone() {
        const text = inputText.value.trim();

        if (!text) {
            alert("변환할 내용을 입력해주세요.");
            inputText.focus();
            return;
        }

        // 로딩 상태 시작
        setLoading(true);

        try {
            const API_BASE = window.location.origin;
            const response = await fetch(`${API_BASE}/api/convert`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    text: text,
                    target_audience: selectedTarget
                })
            });

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.detail || "변환 중 오류가 발생했습니다.");
            }

            const data = await response.json();
            outputText.value = data.converted_text;
            
            // 복사 버튼 노출
            copyBtn.classList.remove("hidden");

        } catch (error) {
            console.error("Conversion Error:", error);
            alert(`오류: ${error.message}`);
        } finally {
            // 로딩 상태 종료
            setLoading(false);
        }
    }

    // 4. 로딩 UI 토글
    function setLoading(isLoading) {
        if (isLoading) {
            convertBtn.disabled = true;
            loadingSpinner.classList.remove("hidden");
            btnText.textContent = "어조 변환 진행 중...";
        } else {
            convertBtn.disabled = false;
            loadingSpinner.classList.add("hidden");
            btnText.textContent = "✨ 정중한 업무 어조로 변환하기";
        }
    }

    // 5. 클립보드 복사 함수
    async function copyToClipboard() {
        const textToCopy = outputText.value;
        if (!textToCopy) return;

        try {
            await navigator.clipboard.writeText(textToCopy);
            showToast("클립보드에 복사되었습니다! 📋");
        } catch (err) {
            // Fallback for older browsers
            outputText.select();
            document.execCommand("copy");
            showToast("클립보드에 복사되었습니다! 📋");
        }
    }

    // 6. Toast 알림
    function showToast(message) {
        toast.textContent = message;
        toast.classList.remove("hidden");
        setTimeout(() => {
            toast.classList.add("hidden");
        }, 2500);
    }

    // 이벤트 리스너 등록
    convertBtn.addEventListener("click", convertTone);
    copyBtn.addEventListener("click", copyToClipboard);
});

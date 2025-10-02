# 사용 가이드

## MCP 서버란?

MCP (Model Context Protocol)는 AI 모델이 외부 도구 및 데이터 소스와 안전하게 상호작용할 수 있게 해주는 프로토콜입니다.

## 제공되는 도구

### 1. 계산기 (calculator)

간단한 수학 연산을 수행합니다.

**사용 예시:**
```
"10과 5를 더해줘"
"100을 4로 나눠줘"
```

**지원 연산:**
- add: 덧셈
- subtract: 뺄셈
- multiply: 곱셈
- divide: 나눗셈

### 2. 날짜/시간 조회 (get_datetime)

현재 날짜와 시간을 다양한 형식으로 반환합니다.

**사용 예시:**
```
"현재 시간 알려줘"
"지금 몇 시야?"
```

**지원 형식:**
- iso: ISO 8601 형식 (기본값)
- korean: 한국어 형식
- unix: Unix 타임스탬프

### 3. 텍스트 변환 (text_transform)

텍스트를 다양한 방식으로 변환합니다.

**사용 예시:**
```
"'Hello World'를 대문자로 바꿔줘"
"이 문장의 글자 수를 세어줘"
```

**지원 변환:**
- uppercase: 대문자로 변환
- lowercase: 소문자로 변환
- reverse: 역순으로 변환
- count: 글자 수 세기

### 4. 에코 (echo)

입력받은 메시지를 그대로 반환합니다. 테스트용입니다.

**사용 예시:**
```
"'안녕하세요'를 echo 해줘"
```

## Cursor에서 설정하기

1. Cursor 설정 열기 (Cmd/Ctrl + ,)
2. "MCP" 검색
3. MCP 설정 파일 편집
4. 다음 내용 추가:

```json
{
  "mcpServers": {
    "test-server": {
      "command": "python3",
      "args": ["/Users/ntoday/test-mcp-server/server.py"]
    }
  }
}
```

## 문제 해결

### 서버가 실행되지 않는 경우

1. Python 버전 확인 (3.8 이상 필요):
   ```bash
   python3 --version
   ```

2. 의존성 설치 확인:
   ```bash
   pip install -r requirements.txt
   ```

3. 서버 파일 권한 확인:
   ```bash
   chmod +x server.py
   ```

### 도구가 작동하지 않는 경우

- Cursor를 재시작해보세요
- MCP 설정이 올바른지 확인하세요
- 서버 경로가 정확한지 확인하세요

## 확장하기

새로운 도구를 추가하려면:

1. `list_tools()` 함수에 새 도구 정의 추가
2. `call_tool()` 함수에 도구 실행 로직 추가
3. 서버 재시작

## 참고 자료

- [MCP 공식 문서](https://modelcontextprotocol.io/)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)


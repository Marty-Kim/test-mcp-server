# 빠른 시작 가이드

## 1단계: 설치 확인

Python 3이 설치되어 있는지 확인합니다:

```bash
python3 --version
```

Python 3.8 이상이 필요합니다.

## 2단계: 테스트 실행

서버가 잘 작동하는지 확인합니다:

```bash
cd /Users/ntoday/test-mcp-server
python3 test_server.py
```

## 3단계: Cursor 설정

### macOS/Linux

1. Cursor 설정 파일 위치로 이동:
   ```bash
   # macOS
   cd ~/Library/Application\ Support/Cursor/User/globalStorage/rooveterinaryinc.roo-cline
   
   # Linux
   cd ~/.config/Cursor/User/globalStorage/rooveterinaryinc.roo-cline
   ```

2. `mcp.json` 파일 편집 (없으면 생성):
   ```json
   {
     "mcpServers": {
       "test-server": {
         "command": "python3",
         "args": [
           "/Users/ntoday/test-mcp-server/server.py"
         ]
       }
     }
   }
   ```

### Windows

1. 설정 파일 위치:
   ```
   %APPDATA%\Cursor\User\globalStorage\rooveterinaryinc.roo-cline
   ```

2. `mcp.json` 파일 편집:
   ```json
   {
     "mcpServers": {
       "test-server": {
         "command": "python",
         "args": [
           "C:\\Users\\YourName\\test-mcp-server\\server.py"
         ]
       }
     }
   }
   ```

## 4단계: Cursor 재시작

설정을 적용하려면 Cursor를 완전히 종료하고 다시 시작합니다.

## 5단계: 사용해보기

Cursor의 채팅 창에서 다음과 같이 물어보세요:

- "10과 5를 더해줘"
- "현재 시간 알려줘"
- "'Hello World'를 대문자로 바꿔줘"
- "'테스트'를 echo 해줘"

## 문제 해결

### 서버가 실행되지 않는 경우

실행 권한 확인:
```bash
chmod +x /Users/ntoday/test-mcp-server/server.py
```

### Cursor에서 도구가 보이지 않는 경우

1. Cursor를 완전히 종료하고 재시작
2. mcp.json 파일 경로가 올바른지 확인
3. Python 경로가 올바른지 확인:
   ```bash
   which python3
   ```

### 로그 확인

서버 실행 시 에러 메시지는 stderr로 출력됩니다. Cursor의 개발자 도구에서 확인할 수 있습니다.

## 다음 단계

- `server.py`를 수정하여 새로운 도구 추가
- 실제 데이터베이스나 API와 연결
- 더 복잡한 비즈니스 로직 구현

즐거운 코딩 되세요! 🚀


#!/usr/bin/env python3
"""
테스트 MCP 서버

이 서버는 MCP (Model Context Protocol)를 구현한 간단한 예제입니다.
다양한 도구(tools)를 제공하여 AI 모델과 상호작용할 수 있습니다.

JSON-RPC 2.0 프로토콜을 사용하여 stdin/stdout으로 통신합니다.
"""

import sys
import json
from datetime import datetime
from typing import Dict, Any, List, Optional


class MCPServer:
    """
    간단한 MCP 서버 구현
    
    JSON-RPC 2.0 메시지를 처리하고 도구를 실행합니다.
    """
    
    def __init__(self, name: str):
        """
        서버 초기화
        
        Args:
            name: 서버 이름
        """
        self.name = name
        self.version = "1.0.0"
    
    def get_tools(self) -> List[Dict[str, Any]]:
        """
        사용 가능한 도구 목록을 반환합니다.
        
        Returns:
            도구 정의 목록
        """
        return [
            {
                "name": "calculator",
                "description": "간단한 수학 계산을 수행합니다. 덧셈, 뺄셈, 곱셈, 나눗셈을 지원합니다.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "operation": {
                            "type": "string",
                            "enum": ["add", "subtract", "multiply", "divide"],
                            "description": "수행할 연산 종류 (add: 덧셈, subtract: 뺄셈, multiply: 곱셈, divide: 나눗셈)"
                        },
                        "a": {
                            "type": "number",
                            "description": "첫 번째 숫자"
                        },
                        "b": {
                            "type": "number",
                            "description": "두 번째 숫자"
                        }
                    },
                    "required": ["operation", "a", "b"]
                }
            },
            {
                "name": "get_datetime",
                "description": "현재 날짜와 시간 정보를 반환합니다.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "format": {
                            "type": "string",
                            "description": "날짜 형식 (iso, korean, unix 중 선택, 기본값: iso)",
                            "enum": ["iso", "korean", "unix"]
                        }
                    }
                }
            },
            {
                "name": "text_transform",
                "description": "텍스트를 다양한 방식으로 변환합니다.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "text": {
                            "type": "string",
                            "description": "변환할 텍스트"
                        },
                        "transform_type": {
                            "type": "string",
                            "enum": ["uppercase", "lowercase", "reverse", "count"],
                            "description": "변환 종류 (uppercase: 대문자, lowercase: 소문자, reverse: 역순, count: 글자 수)"
                        }
                    },
                    "required": ["text", "transform_type"]
                }
            },
            {
                "name": "echo",
                "description": "입력받은 메시지를 그대로 반환합니다. 테스트용 도구입니다.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "message": {
                            "type": "string",
                            "description": "반환할 메시지"
                        }
                    },
                    "required": ["message"]
                }
            }
        ]
    
    def execute_tool(self, name: str, arguments: Dict[str, Any]) -> str:
        """
        도구를 실행하고 결과를 반환합니다.
        
        Args:
            name: 실행할 도구 이름
            arguments: 도구에 전달할 인자
            
        Returns:
            도구 실행 결과 문자열
        """
        
        # 계산기 도구
        if name == "calculator":
            operation = arguments.get("operation")
            a = arguments.get("a")
            b = arguments.get("b")
            
            try:
                if operation == "add":
                    result = a + b
                    return f"{a} + {b} = {result}"
                elif operation == "subtract":
                    result = a - b
                    return f"{a} - {b} = {result}"
                elif operation == "multiply":
                    result = a * b
                    return f"{a} × {b} = {result}"
                elif operation == "divide":
                    if b == 0:
                        return "오류: 0으로 나눌 수 없습니다."
                    result = a / b
                    return f"{a} ÷ {b} = {result}"
                else:
                    return f"오류: 알 수 없는 연산 '{operation}'"
            
            except Exception as e:
                return f"계산 중 오류 발생: {str(e)}"
        
        # 날짜/시간 도구
        elif name == "get_datetime":
            format_type = arguments.get("format", "iso")
            now = datetime.now()
            
            if format_type == "iso":
                result = now.isoformat()
            elif format_type == "korean":
                result = now.strftime("%Y년 %m월 %d일 %H시 %M분 %S초")
            elif format_type == "unix":
                result = str(int(now.timestamp()))
            else:
                result = now.isoformat()
            
            return f"현재 시간: {result}"
        
        # 텍스트 변환 도구
        elif name == "text_transform":
            text = arguments.get("text", "")
            transform_type = arguments.get("transform_type")
            
            if transform_type == "uppercase":
                return text.upper()
            elif transform_type == "lowercase":
                return text.lower()
            elif transform_type == "reverse":
                return text[::-1]
            elif transform_type == "count":
                return f"글자 수: {len(text)}자 (공백 포함)"
            else:
                return text
        
        # 에코 도구
        elif name == "echo":
            message = arguments.get("message", "")
            return f"Echo: {message}"
        
        # 알 수 없는 도구
        else:
            return f"오류: 알 수 없는 도구 '{name}'"
    
    def handle_request(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """
        JSON-RPC 요청을 처리합니다.
        
        Args:
            request: JSON-RPC 요청 객체
            
        Returns:
            JSON-RPC 응답 객체
        """
        method = request.get("method")
        params = request.get("params", {})
        request_id = request.get("id")
        
        try:
            # 초기화 요청
            if method == "initialize":
                result = {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {
                        "tools": {}
                    },
                    "serverInfo": {
                        "name": self.name,
                        "version": self.version
                    }
                }
            
            # 도구 목록 조회
            elif method == "tools/list":
                result = {
                    "tools": self.get_tools()
                }
            
            # 도구 실행
            elif method == "tools/call":
                tool_name = params.get("name")
                arguments = params.get("arguments", {})
                
                output = self.execute_tool(tool_name, arguments)
                
                result = {
                    "content": [
                        {
                            "type": "text",
                            "text": output
                        }
                    ]
                }
            
            # 알 수 없는 메서드
            else:
                raise Exception(f"알 수 없는 메서드: {method}")
            
            # 성공 응답
            return {
                "jsonrpc": "2.0",
                "id": request_id,
                "result": result
            }
        
        except Exception as e:
            # 에러 응답
            return {
                "jsonrpc": "2.0",
                "id": request_id,
                "error": {
                    "code": -32603,
                    "message": str(e)
                }
            }
    
    def run(self):
        """
        서버를 실행합니다.
        
        stdin에서 JSON-RPC 메시지를 읽고 stdout으로 응답을 출력합니다.
        """
        # stderr로 디버그 메시지 출력 (stdout은 JSON-RPC 통신용으로 사용)
        sys.stderr.write(f"{self.name} 서버가 시작되었습니다.\n")
        sys.stderr.flush()
        
        # stdin에서 한 줄씩 읽어서 처리
        for line in sys.stdin:
            line = line.strip()
            if not line:
                continue
            
            try:
                # JSON 파싱
                request = json.loads(line)
                
                # 요청 처리
                response = self.handle_request(request)
                
                # 응답 출력
                sys.stdout.write(json.dumps(response) + "\n")
                sys.stdout.flush()
            
            except json.JSONDecodeError as e:
                # JSON 파싱 에러
                error_response = {
                    "jsonrpc": "2.0",
                    "id": None,
                    "error": {
                        "code": -32700,
                        "message": f"JSON 파싱 오류: {str(e)}"
                    }
                }
                sys.stdout.write(json.dumps(error_response) + "\n")
                sys.stdout.flush()
            
            except Exception as e:
                # 기타 에러
                sys.stderr.write(f"오류 발생: {str(e)}\n")
                sys.stderr.flush()


def main():
    """메인 엔트리포인트"""
    server = MCPServer("test-mcp-server")
    server.run()


if __name__ == "__main__":
    main()


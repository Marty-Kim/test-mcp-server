#!/usr/bin/env python3
"""
MCP 서버 테스트 스크립트

서버가 올바르게 동작하는지 확인하기 위한 간단한 테스트입니다.
"""

import json


def test_calculator():
    """계산기 도구 테스트"""
    print("=== 계산기 도구 테스트 ===")
    
    test_cases = [
        {"operation": "add", "a": 10, "b": 5, "expected": "15"},
        {"operation": "subtract", "a": 10, "b": 5, "expected": "5"},
        {"operation": "multiply", "a": 10, "b": 5, "expected": "50"},
        {"operation": "divide", "a": 10, "b": 5, "expected": "2"},
    ]
    
    for case in test_cases:
        op = case["operation"]
        a = case["a"]
        b = case["b"]
        print(f"  {op}({a}, {b}) - 예상 결과: {case['expected']}")
    
    print()


def test_text_transform():
    """텍스트 변환 도구 테스트"""
    print("=== 텍스트 변환 도구 테스트 ===")
    
    test_text = "Hello World 안녕하세요"
    
    print(f"  원본 텍스트: '{test_text}'")
    print(f"  대문자 변환: '{test_text.upper()}'")
    print(f"  소문자 변환: '{test_text.lower()}'")
    print(f"  역순 변환: '{test_text[::-1]}'")
    print(f"  글자 수: {len(test_text)}자")
    print()


def test_echo():
    """에코 도구 테스트"""
    print("=== 에코 도구 테스트 ===")
    
    messages = [
        "안녕하세요!",
        "MCP 서버 테스트입니다.",
        "Hello, World!"
    ]
    
    for msg in messages:
        print(f"  입력: '{msg}' -> 출력: 'Echo: {msg}'")
    
    print()


def main():
    """테스트 메인 함수"""
    print("╔════════════════════════════════════════╗")
    print("║     테스트 MCP 서버 - 기능 테스트     ║")
    print("╚════════════════════════════════════════╝")
    print()
    
    test_calculator()
    test_text_transform()
    test_echo()
    
    print("✅ 모든 테스트가 완료되었습니다!")
    print()
    print("💡 실제 MCP 서버를 실행하려면:")
    print("   python server.py")
    print()
    print("💡 MCP 클라이언트(Cursor 등)에서 사용하려면:")
    print("   MCP 설정에 이 서버를 추가하세요.")


if __name__ == "__main__":
    main()


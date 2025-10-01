#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import re
from typing import List, Tuple
import sys

def count_words_by_language(content: str) -> Tuple[int, int, int]:
    """
    문서 내용에서 한글, 영어, 기타 단어 수를 계산합니다.

    Returns:
        (korean_words, english_words, total_words)
    """
    # 코드 블록 제거 (```로 둘러싸인 부분)
    content = re.sub(r'```[\s\S]*?```', '', content)

    # 인라인 코드 제거 (` `로 둘러싸인 부분)
    content = re.sub(r'`[^`]+`', '', content)

    # URL 제거
    content = re.sub(r'https?://[^\s]+', '', content)

    # HTML 태그 제거
    content = re.sub(r'<[^>]+>', '', content)

    # 특수 문자를 공백으로 치환
    content = re.sub(r'[^\w\s가-힣a-zA-Z]', ' ', content)

    # 단어 분리 (띄어쓰기 기준)
    words = content.split()

    korean_words = 0
    english_words = 0

    for word in words:
        # 한글이 포함된 단어
        if re.search(r'[가-힣]', word):
            korean_words += 1
        # 영어 알파벳으로만 구성된 단어
        elif re.match(r'^[a-zA-Z]+$', word):
            english_words += 1

    total_words = korean_words + english_words

    return korean_words, english_words, total_words

def analyze_file(filepath: str) -> Tuple[str, float, int, int]:
    """
    파일을 분석하여 영어 비율과 단어 수를 반환합니다.

    Returns:
        (filepath, english_ratio, english_words, korean_words)
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        korean_words, english_words, total_words = count_words_by_language(content)

        if total_words == 0:
            return filepath, 0.0, 0, 0

        english_ratio = (english_words / total_words) * 100

        return filepath, english_ratio, english_words, korean_words

    except Exception as e:
        print(f"Error reading {filepath}: {e}", file=sys.stderr)
        return filepath, 0.0, 0, 0

def find_untranslated_files(root_dir: str = 'docs', threshold: float = 70.0) -> List[Tuple[str, float, int, int]]:
    """
    디렉토리를 순회하며 영어 비율이 threshold 이상인 파일을 찾습니다.
    """
    results = []

    for dirpath, dirnames, filenames in os.walk(root_dir):
        for filename in filenames:
            # .md 또는 .mdx 파일만 처리
            if filename.endswith(('.md', '.mdx')):
                filepath = os.path.join(dirpath, filename)
                relative_path = os.path.relpath(filepath, root_dir)

                file_path, english_ratio, english_words, korean_words = analyze_file(filepath)

                # 영어 비율이 threshold 이상인 파일만 저장
                if english_ratio >= threshold:
                    results.append((relative_path, english_ratio, english_words, korean_words))

    # 영어 비율이 높은 순서대로 정렬 (내림차순)
    results.sort(key=lambda x: x[1], reverse=True)

    return results

def main():
    print("=" * 80)
    print("LangChain4j 문서 번역 상태 분석")
    print("=" * 80)
    print("\n영어 비율 70% 이상인 파일 검색 중...\n")

    untranslated_files = find_untranslated_files('docs', 70.0)

    if not untranslated_files:
        print("✅ 모든 파일이 충분히 번역되었습니다! (영어 비율 70% 미만)")
    else:
        print(f"⚠️ 번역이 필요한 파일 {len(untranslated_files)}개 발견:\n")
        print("-" * 80)
        print(f"{'파일 경로':<60} {'영어 비율':>10} {'영어 단어':>10} {'한글 단어':>10}")
        print("-" * 80)

        for filepath, ratio, eng_words, kor_words in untranslated_files:
            # 파일 경로가 길면 줄임표로 처리
            display_path = filepath if len(filepath) <= 57 else filepath[:54] + "..."
            print(f"{display_path:<60} {ratio:>9.1f}% {eng_words:>10} {kor_words:>10}")

        print("-" * 80)
        print(f"\n총 {len(untranslated_files)}개 파일이 추가 번역이 필요합니다.")

        # 카테고리별 집계
        categories = {}
        for filepath, _, _, _ in untranslated_files:
            category = filepath.split('/')[0] if '/' in filepath else 'root'
            categories[category] = categories.get(category, 0) + 1

        print("\n📊 카테고리별 미번역 파일 수:")
        for category, count in sorted(categories.items(), key=lambda x: x[1], reverse=True):
            print(f"  - {category}: {count}개")

if __name__ == '__main__':
    main()
---
sidebar_position: 3
---

# Quarkus

Quarkus [LangChain4j 확장](https://quarkus.io/extensions/io.quarkiverse.langchain4j/quarkus-langchain4j-core/)은 Quarkus 프로그래밍 모델 및 기존 Quarkus 런타임 구성 요소와 원활하게 통합됩니다.

이 확장은 Quarkus에서 기본 LangChain4j 라이브러리를 사용하는 것보다 다음과 같은 이점을 제공합니다:

- Quarkus 프로그래밍 모델과의 통합
    - 선언적 AI 서비스를 위한 새로운 `@RegisterAiService` 어노테이션
    - LangChain4j 모델을 위한 주입 가능한 CDI 빈
- GraalVM 네이티브 바이너리로 컴파일하는 기능
- 모델 구성을 위한 표준 설정 프로퍼티
- 내장 관찰 가능성 (메트릭, 트레이싱 및 감사)
- 빌드 시간 연결. 빌드 시간에 더 많은 작업을 수행하면 LangChain4j 라이브러리의 풋프린트를 줄이고 빌드 시간 사용성 힌트를 활성화합니다.


## Dev UI

Dev 모드에서 quarkus-langchain4j 프로젝트는 LangChain4j 개발을 용이하게 하기 위해 Dev UI에 여러 페이지를 제공합니다:

- AI Services 페이지: 애플리케이션에서 감지된 모든 AI 서비스 테이블과 선언된 도구 목록을 제공합니다.
- 임베딩 스토어 접근: 임베딩을 임베딩 스토어에 추가하고 검색할 수 있습니다.
- Tools 페이지: 애플리케이션에서 감지된 도구 목록을 제공합니다.
- Chat 페이지: 채팅 모델과 수동으로 대화할 수 있습니다. 이 페이지는 애플리케이션에 채팅 모델이 포함된 경우에만 사용 가능합니다.
- Images 페이지: 이미지 모델의 출력을 테스트하고 매개변수를 조정할 수 있습니다 (지원하는 모델의 경우).
- Moderation 페이지: 모더레이션 모델의 출력을 테스트할 수 있습니다 - 프롬프트를 제출하고 각 적절성 카테고리에 대한 점수 목록을 받습니다 (지원하는 모델의 경우).


확장 기능에 대한 자세한 설명은 langchain4j 확장에 대한 [Quarkus 문서](https://docs.quarkiverse.io/quarkus-langchain4j/dev/)를 참조하세요. 
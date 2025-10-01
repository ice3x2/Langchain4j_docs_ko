---
sidebar_position: 1
title: 소개
---

# 소개

환영합니다!

LangChain4j의 목표는 LLM을 Java 애플리케이션에 통합하는 것을 단순화하는 것입니다.

방법은 다음과 같습니다:
1. **통합 API:**
   LLM 제공자(OpenAI 또는 Google Vertex AI 등)와 임베딩(벡터) 스토어(Pinecone 또는 Milvus 등)는
   고유한 API를 사용합니다. LangChain4j는 각각에 대한 특정 API를 학습하고 구현할 필요를 없애기 위해 통합 API를 제공합니다.
   다양한 LLM이나 임베딩 스토어를 실험하려면 코드를 다시 작성할 필요 없이 쉽게 전환할 수 있습니다.
   LangChain4j는 현재 [15개 이상의 인기 있는 LLM 제공자](/integrations/language-models/)와
   [20개 이상의 임베딩 스토어](/integrations/embedding-stores/)를 지원합니다.
2. **포괄적인 툴박스:**
   2023년 초부터 커뮤니티는 수많은 LLM 기반 애플리케이션을 구축하면서
   공통 추상화, 패턴 및 기술을 식별해왔습니다. LangChain4j는 이러한 것들을 즉시 사용 가능한 패키지로 다듬었습니다.
   우리의 툴박스에는 저수준 프롬프트 템플릿, 채팅 메모리 관리, 함수 호출부터
   에이전트 및 RAG와 같은 고수준 패턴까지 다양한 도구가 포함되어 있습니다.
   각 추상화에 대해 일반적인 기술을 기반으로 한 여러 즉시 사용 가능한 구현과 함께 인터페이스를 제공합니다.
   챗봇을 구축하든 데이터 수집부터 검색까지 완전한 파이프라인을 갖춘 RAG를 개발하든,
   LangChain4j는 다양한 옵션을 제공합니다.
3. **수많은 예제:**
   이러한 [예제](https://github.com/langchain4j/langchain4j-examples)는 다양한 LLM 기반 애플리케이션 생성을 시작하는 방법을 보여주며,
   영감을 제공하고 빠르게 구축을 시작할 수 있도록 합니다.

LangChain4j는 ChatGPT 열풍 속에서 2023년 초에 개발을 시작했습니다.
우리는 수많은 Python 및 JavaScript LLM 라이브러리 및 프레임워크에 대한 Java 대응 물이 부족함을 니깨달았고,
이를 해결해야 했습니다!
비록 우리 이름에 "LangChain"이 들어가 있지만, 이 프로젝트는 LangChain, Haystack,
LlamaIndex 및 더 넓은 커뮤니티의 아이디어와 개념을 융합하고 우리만의 혁신을 더한 것입니다.

우리는 커뮤니티 개발을 적극적으로 모니터링하며, 새로운 기술과 통합을 신속하게 포함하여
항상 최신 상태를 유지할 수 있도록 합니다.
라이브러리는 활발한 개발 중에 있습니다. 일부 기능은 여전히 작업 중이지만,
핵심 기능은 준비되어 있어 지금 바로 LLM 기반 앱을 구축하기 시작할 수 있습니다!

더 쉽게 통합할 수 있도록 LangChain4j는
[Quarkus](/tutorials/quarkus-integration), [Spring Boot](/tutorials/spring-boot-integration), [Helidon](/tutorials/helidon-integration) 및 [Micronaut](/tutorials/micronaut-integration)과의 통합도 포함합니다


## LangChain4j 기능
- [15개 이상의 LLM 제공자](/integrations/language-models)와 통합
- [20개 이상의 임베딩(벡터) 스토어](/integrations/embedding-stores)와 통합
- [15개 이상의 임베딩 모델](/category/embedding-models)과 통합
- [5개의 이미지 생성 모델](/category/image-models)과 통합
- [2개의 점수 매기기(리랭킹) 모델](/category/scoring-reranking-models)과 통합
- 하나의 모더레이션 모델(OpenAI)과 통합
- 텍스트와 이미지 입력 지원(멀티모달)
- [AI 서비스](/tutorials/ai-services) (고수준 LLM API)
- 프롬프트 템플릿
- 영구 및 인메모리 [채팅 메모리](/tutorials/chat-memory) 알고리즘 구현: 메시지 윈도우와 토큰 윈도우
- [LLM으로부터의 응답 스트리밍](/tutorials/response-streaming)
- 일반적인 Java 타입과 사용자 정의 POJO를 위한 출력 파서
- [도구(함수 호출)](/tutorials/tools)
- 동적 도구(동적으로 생성된 LLM 코드 실행)
- [RAG (검색 증강 생성)](/tutorials/rag):
  - 수집:
    - 다양한 소스(파일 시스템, URL, GitHub, Azure Blob Storage, Amazon S3 등)에서 다양한 유형의 문서(TXT, PDF, DOC, PPT, XLS 등) 가져오기
    - 여러 분할 알고리즘을 사용하여 문서를 더 작은 세그먼트로 분할
    - 문서 및 세그먼트의 후처리
    - 임베딩 모델을 사용한 세그먼트 임베딩
    - 임베딩(벡터) 스토어에 임베딩 저장
  - 검색 (단순 및 고급):
    - 쿼리 변환 (확장, 압축)
    - 쿼리 라우팅
    - 벡터 스토어 및/또는 사용자 정의 소스에서 검색
    - 리랭킹
    - 상호 순위 융합(Reciprocal Rank Fusion)
    - RAG 흐름의 각 단계 사용자 정의
- 텍스트 분류
- 토큰화 및 토큰 수 추정을 위한 도구
- [Kotlin 확장](/tutorials/kotlin): Kotlin의 코루틴 기능을 사용한 채팅 상호작용의 비동기 논블로킹 처리

## 2단계 추상화
LangChain4j는 두 단계의 추상화 수준에서 작동합니다:
- 저수준. 이 수준에서는 가장 많은 자유를 가지며
[ChatModel](/tutorials/chat-and-language-models), `UserMessage`, `AiMessage`, `EmbeddingStore`, `Embedding` 등과 같은
모든 저수준 구성 요소에 액세스할 수 있습니다.
이들은 LLM 기반 애플리케이션의 "프리미티브"입니다.
그것들을 결합하는 방법에 대한 완전한 제어권을 가지지만, 더 많은 글루 코드를 작성해야 합니다.
- 고수준. 이 수준에서는 [AI Services](/tutorials/ai-services)와 같은 고수준 API를 사용하여 LLM과 상호작용하며,
모든 복잡성과 보일러플레이트를 숨겨줍니다.
여전히 동작을 조정하고 미세 조정할 수 있는 유연성이 있지만, 선언적 방식으로 수행됩니다.

[![](/img/langchain4j-components.png)](/intro)


## LangChain4j 라이브러리 구조
LangChain4j는 모듈식 설계를 특징으로 하며 다음을 포함합니다:
- `langchain4j-core` 모듈은 핵심 추상화(`ChatModel` 및 `EmbeddingStore` 등)와 해당 API를 정의합니다.
- 주 `langchain4j` 모듈은 문서 로더, [채팅 메모리](/tutorials/chat-memory) 구현 및 [AI Services](/tutorials/ai-services)와 같은 고수준 기능과 같은 유용한 도구를 포함합니다.
- 다양한 `langchain4j-{integration}` 모듈은 각각 다양한 LLM 제공자 및 임베딩 스토어와 LangChain4j로의 통합을 제공합니다.
  `langchain4j-{integration}` 모듈을 독립적으로 사용할 수 있습니다. 추가 기능이 필요하면 주 `langchain4j` 의존성을 가져오기만 하면 됩니다.


## LangChain4j 리포지토리
- [메인 리포지토리](https://github.com/langchain4j/langchain4j)
- [Quarkus 확장](https://github.com/quarkiverse/quarkus-langchain4j)
- [Spring Boot 통합](https://github.com/langchain4j/langchain4j-spring)
- [커뮤니티 통합](https://github.com/langchain4j/langchain4j-community)
- [예제](https://github.com/langchain4j/langchain4j-examples)
- [커뮤니티 리소스](https://github.com/langchain4j/langchain4j-community-resources)
- [인프로세스 임베딩](https://github.com/langchain4j/langchain4j-embeddings)


## 사용 사례
왜 이 모든 것이 필요한지 경두할 수 있습니다.
다음은 몇 가지 예시입니다:

- 데이터에 액세스하고 원하는 방식으로 작동하는 사용자 정의 AI 기반 챗봇을 구현하기를 원합니다:
  - 고객 지원 챗봇이 할 수 있는 일:
    - 고객 질문에 정중하게 답변
    - 주문 처리/변경/취소
  - 교육 보조 에이전트가 할 수 있는 일:
    - 다양한 과목 교육
    - 불분명한 부분 설명
    - 사용자의 이해/지식 평가
- 많은 비정형 데이터(파일, 웹 페이지 등)를 처리하고 그로부터 정형 정보를 추출하려고 합니다.
  예를 들어:
  - 고객 리뷰 및 지원 채팅 기록에서 통찰력 추출
  - 경쟁업체 웹사이트에서 흥미로운 정보 추출
  - 구직자 이력서에서 통찰력 추출
- 정보를 생성하려고 합니다. 예를 들어:
  - 각 고객에게 맞춤화된 이메일
  - 앱/웹사이트용 콘텐츠:
    - 블로그 포스트
    - 스토리
- 정보를 변환하려고 합니다. 예를 들어:
  - 요약
  - 교정 및 재작성
  - 번역

## 커뮤니티 통합
LangChain4j는 [커뮤니티 리포지토리](https://github.com/langchain4j/langchain4j-community)에서 일부 통합을 유지 관리합니다.
이들은 메인 리포지토리의 통합과 동일한 기능을 지원합니다.
두 가지의 유일한 차이점은 커뮤니티가 메인 리포지토리와 다른 아티팩트 및 패키지 이름을 가지고 있다는 것입니다(즉, 아티팩트 및 패키지 이름에 `community` 접두사가 있음).
커뮤니티는 일부 통합의 유지 관리를 분리하여 메인 리포지토리를 더 쉽게 유지 관리할 수 있도록 만들어졌습니다.

---
sidebar_position: 29
---

# Helidon 통합

[Helidon](https://helidon.io/)은 Helidon의 프로그래밍 모델과 스타일을 활용하면서 AI 기반 애플리케이션 구축을 단순화하는 LangChain4j 통합 모듈을 제공합니다.

LangChain4j 통합 기능에 대한 자세한 설명과 사용법은 [여기](https://helidon.io/docs/latest/se/integrations/langchain4j/langchain4j)에서 확인할 수 있습니다.

## 지원 버전

Helidon의 LangChain4j 통합은 Java 21과 Helidon 4.2가 필요합니다.

## 예제

여러분이 탐색할 수 있도록 몇 가지 샘플 애플리케이션을 만들었습니다. 이러한 샘플은 Helidon 애플리케이션에서 LangChain4j를 사용하는 모든 측면을 보여줍니다.

### Coffee Shop Assistant
Coffee Shop Assistant는 커피숍을 위한 AI 기반 어시스턴트를 구축하는 방법을 보여주는 데모 애플리케이션입니다. 이 어시스턴트는 메뉴에 대한 질문에 답하고, 추천을 제공하며, 주문을 생성할 수 있습니다. JSON 파일에서 초기화된 임베딩 스토어를 활용합니다.

주요 기능:
- OpenAI 채팅 모델과의 통합
- 임베딩 모델, 임베딩 스토어, 인제스터 및 콘텐츠 리트리버 활용
- 의존성 주입을 위한 Helidon Inject
- JSON 파일에서 임베딩 스토어 초기화
- 상호작용을 향상시키는 콜백 함수 지원

확인해보세요:
- [Helidon SE용 Coffee Shop Assistant](https://github.com/helidon-io/helidon-examples/tree/helidon-4.x/examples/integrations/langchain4j/coffee-shop-assistant-se)
- [Helidon MP용 Coffee Shop Assistant](https://github.com/helidon-io/helidon-examples/tree/helidon-4.x/examples/integrations/langchain4j/coffee-shop-assistant-mp)

### 실습 랩

Coffee Shop Assistant를 구축하는 방법에 대한 단계별 지침이 포함된 실습 랩도 제공합니다:

[HOL: Helidon과 LangChain4j로 AI 기반 애플리케이션 구축하기](https://github.com/helidon-io/helidon-labs/tree/main/hols/langchain4j)


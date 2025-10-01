---
sidebar_position: 9
---

# Helidon

[Helidon](https://helidon.io/)은 Helidon의 프로그래밍 모델과 스타일을 활용하면서 AI 기반 애플리케이션 구축을 간소화하는 LangChain4j 통합 모듈을 제공합니다.

Helidon의 LangChain4j 통합은 LangChain4j 라이브러리를 수동으로 추가하는 대신 다음과 같은 이점을 제공합니다:

- Helidon Inject와의 통합
    - 설정을 기반으로 선택된 LangChain4j 구성 요소를 자동으로 생성하고 Helidon 서비스 레지스트리에 등록합니다.
- 설정보다 규칙
    - 합리적인 기본값을 제공하여 설정을 간소화하고, 일반적인 사용 사례에 대한 수동 설정을 줄입니다.
- 선언적 AI 서비스
    - 선언적 프로그래밍 모델 내에서 LangChain4j의 AI 서비스를 지원하여 깔끔하고 관리하기 쉬운 코드 구조를 가능하게 합니다.
- CDI와의 통합
    - Helidon Inject to CDI 브리지를 사용하여 Helidon MP (MicroProfile) 애플리케이션과 같은 CDI 환경에서 LangChain4j 구성 요소를 사용할 수 있습니다.

이러한 기능들은 Helidon 애플리케이션에 LangChain4j를 통합하는 복잡성을 크게 줄여줍니다.

LangChain4j 통합 기능에 대한 자세한 설명과 사용법은 [Helidon 문서](https://helidon.io/docs/latest/se/integrations/langchain4j/langchain4j)를 참조하세요.

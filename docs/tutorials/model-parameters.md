---
sidebar_position: 4
---

# 모델 매개변수

선택한 모델과 제공자에 따라 다음을 정의하는 다양한 매개변수를 조정할 수 있습니다:
- 모델의 출력: 생성된 콘텐츠(텍스트, 이미지)의 창의성 또는 결정성 수준,
생성된 콘텐츠의 양 등.
- 연결성: 기본 URL, 인증 키, 타임아웃, 재시도, 로깅 등.

일반적으로 모든 매개변수와 그 의미는 모델 제공자의 웹사이트에서 찾을 수 있습니다.
예를 들어, OpenAI API의 매개변수는 https://platform.openai.com/docs/api-reference/chat
(최신 버전)에서 찾을 수 있으며 다음과 같은 옵션을 포함합니다:

| 매개변수            | 설명                                                                                                                                                                                       | 타입      |
|--------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|
| `modelName`        | 사용할 모델의 이름 (예: gpt-4o, gpt-4o-mini 등)                                                                                                                                            | `String`  |
| `temperature`      | 0과 2 사이에서 사용할 샘플링 온도. 0.8과 같은 높은 값은 출력을 더 무작위하게 만들고, 0.2와 같은 낮은 값은 더 집중적이고 결정적으로 만듭니다.                                              | `Double`  |
| `maxTokens`        | 채팅 완성에서 생성할 수 있는 최대 토큰 수.                                                                                                                                                 | `Integer` |
| `frequencyPenalty` | -2.0과 2.0 사이의 숫자. 양수 값은 지금까지 텍스트에서의 기존 빈도를 기반으로 새 토큰에 페널티를 부과하여 모델이 동일한 라인을 그대로 반복할 가능성을 줄입니다.                           | `Double`  |
| `...`              | ...                                                                                                                                                                                        | `...`     |

OpenAI LLM의 전체 매개변수 목록은 [OpenAI 언어 모델 페이지](/integrations/language-models/open-ai)를 참조하세요.
모델별 매개변수 및 기본값의 전체 목록은 별도의 모델 페이지
(통합, 언어 모델 및 이미지 모델 섹션)에서 찾을 수 있습니다.

`*Model`은 두 가지 방법으로 생성할 수 있습니다:
- API 키와 같은 필수 매개변수만 받는 정적 팩토리,
다른 모든 필수 매개변수는 적절한 기본값으로 설정됩니다.
- 빌더 패턴: 여기서는 각 매개변수의 값을 지정할 수 있습니다.


## 모델 빌더
빌더 패턴을 사용하여 모델의 모든 사용 가능한 매개변수를 다음과 같이 설정할 수 있습니다:
```java
OpenAiChatModel model = OpenAiChatModel.builder()
        .apiKey(System.getenv("OPENAI_API_KEY"))
        .modelName("gpt-4o-mini")
        .temperature(0.3)
        .timeout(ofSeconds(60))
        .logRequests(true)
        .logResponses(true)
        .build();
```

## Quarkus에서 매개변수 설정하기
Quarkus 애플리케이션에서 LangChain4j 매개변수는 다음과 같이 `application.properties` 파일에 설정할 수 있습니다:
```
quarkus.langchain4j.openai.api-key=${OPENAI_API_KEY}
quarkus.langchain4j.openai.chat-model.temperature=0.5
quarkus.langchain4j.openai.timeout=60s
```

흥미롭게도, 디버깅, 조정 또는 사용 가능한 모든 매개변수를 확인하기 위해
Quarkus DEV UI를 살펴볼 수 있습니다.
이 대시보드에서는 실행 중인 인스턴스에 즉시 반영되는 변경을 할 수 있으며,
변경 사항은 코드에 자동으로 적용됩니다.
DEV UI는 `quarkus dev` 명령으로 Quarkus 애플리케이션을 실행하여 접근할 수 있으며,
localhost:8080/q/dev-ui (또는 애플리케이션을 배포한 위치)에서 찾을 수 있습니다.

![](/img/quarkus-dev-ui-parameters.png)

Quarkus 통합에 대한 자세한 정보는 [여기](/tutorials/quarkus-integration)에서 찾을 수 있습니다.

## Spring Boot에서 매개변수 설정하기
[Spring Boot 스타터](https://github.com/langchain4j/langchain4j-spring) 중 하나를 사용하는 경우,
다음과 같이 `application.properties` 파일에서 모델 매개변수를 구성할 수 있습니다:
```
langchain4j.open-ai.chat-model.api-key=${OPENAI_API_KEY}
langchain4j.open-ai.chat-model.model-name=gpt-4-1106-preview
...
```
지원되는 프로퍼티의 전체 목록은
[여기](https://github.com/langchain4j/langchain4j-spring/blob/main/langchain4j-open-ai-spring-boot-starter/src/main/java/dev/langchain4j/openai/spring/AutoConfig.java)에서 찾을 수 있습니다.

Spring Boot 통합에 대한 자세한 정보는 [여기](/tutorials/spring-boot-integration)에서 찾을 수 있습니다.

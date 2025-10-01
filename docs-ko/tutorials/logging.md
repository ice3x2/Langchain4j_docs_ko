---
sidebar_position: 30
---

# 로깅

LangChain4j는 로깅을 위해 [SLF4J](https://www.slf4j.org/)를 사용하며,
[Logback](https://logback.qos.ch/)이나 [Log4j](https://logging.apache.org/log4j/2.x/index.html)와 같이 원하는 로깅 백엔드를 플러그인할 수 있습니다.

## 순수 Java

모델 인스턴스를 생성할 때 `.logRequests(true)`와 `.logResponses(true)`를 설정하여
LLM에 대한 각 요청과 응답의 로깅을 활성화할 수 있습니다:
```java
OpenAiChatModel.builder()
    ...
    .logRequests(true)
    .logResponses(true)
    .build();
```

의존성에 SLF4J 로깅 백엔드 중 하나가 있는지 확인하세요. 예를 들어, Logback:
```xml
<dependency>
    <groupId>ch.qos.logback</groupId>
    <artifactId>logback-classic</artifactId>
    <version>1.5.8</version>
</dependency>
```

## Quarkus

[Quarkus 통합](/tutorials/quarkus-integration)을 사용할 때,
로깅은 `application.properties` 파일에서 구성됩니다:

```properties
...
quarkus.langchain4j.openai.chat-model.log-requests = true
quarkus.langchain4j.openai.chat-model.log-responses = true
quarkus.log.console.enable = true
quarkus.log.file.enable = false
```

이러한 속성은 애플리케이션을 개발 모드(`mvn quarkus:dev`)로 실행할 때
Quarkus Dev UI에서도 설정하고 변경할 수 있습니다.
Dev UI는 `http://localhost:8080/q/dev-ui`에서 사용할 수 있습니다.

## Spring Boot

[Spring Boot 통합](/tutorials/spring-boot-integration)을 사용할 때,
로깅은 `application.properties` 파일에서 구성됩니다:

```properties
...
langchain4j.open-ai.chat-model.log-requests = true
langchain4j.open-ai.chat-model.log-responses = true
logging.level.dev.langchain4j = DEBUG
```
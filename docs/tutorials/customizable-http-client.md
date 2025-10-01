---
sidebar_position: 33
---

# 사용자 정의 가능한 HTTP 클라이언트

일부 LangChain4j 모듈(현재 OpenAI 및 Ollama)은 LLM 제공자 API를 호출하는 데 사용되는
HTTP 클라이언트를 사용자 정의할 수 있도록 지원합니다.

`langchain4j-http-client` 모듈은 `HttpClient` SPI를 구현하며,
이는 해당 모듈에서 LLM 제공자의 REST API를 호출하는 데 사용됩니다.
이는 기본 HTTP 클라이언트를 사용자 정의할 수 있고,
`HttpClient` SPI를 구현하여 다른 HTTP 클라이언트를 통합할 수 있음을 의미합니다.

현재 2개의 기본 제공 구현이 있습니다:
- `langchain4j-http-client-jdk` 모듈의 `JdkHttpClient`.
지원되는 모듈(예: `langchain4j-open-ai`)을 사용할 때 기본적으로 사용됩니다.
- `langchain4j-http-client-spring-restclient`의 `SpringRestClient`.
지원되는 모듈의 Spring Boot 스타터(예: `langchain4j-open-ai-spring-boot-starter`)를 사용할 때 기본적으로 사용됩니다.

## JDK의 `HttpClient` 사용자 정의

```java
HttpClient.Builder httpClientBuilder = HttpClient.newBuilder()
        .sslContext(...);

JdkHttpClientBuilder jdkHttpClientBuilder = JdkHttpClient.builder()
        .httpClientBuilder(httpClientBuilder);

OpenAiChatModel model = OpenAiChatModel.builder()
        .httpClientBuilder(jdkHttpClientBuilder)
        .apiKey(System.getenv("OPENAI_API_KEY"))
        .modelName("gpt-4o-mini")
        .build();
```

## Spring의 `RestClient` 사용자 정의

```java
RestClient.Builder restClientBuilder = RestClient.builder()
        .requestFactory(new HttpComponentsClientHttpRequestFactory());

SpringRestClientBuilder springRestClientBuilder = SpringRestClient.builder()
        .restClientBuilder(restClientBuilder)
        .streamingRequestExecutor(new VirtualThreadTaskExecutor());

OpenAiChatModel model = OpenAiChatModel.builder()
        .httpClientBuilder(springRestClientBuilder)
        .apiKey(System.getenv("OPENAI_API_KEY"))
        .modelName("gpt-4o-mini")
        .build();
```

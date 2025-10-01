---
sidebar_position: 15
---

# OpenAI

:::note

이것은 OpenAI REST API의 사용자 정의 Java 구현을 사용하는 `OpenAI` 통합 문서입니다. Quarkus(Quarkus REST 클라이언트 사용)와 Spring(Spring의 RestClient 사용)에서 가장 잘 작동합니다.

Quarkus를 사용하는 경우
[Quarkus LangChain4j 문서](https://docs.quarkiverse.io/quarkus-langchain4j/dev/openai.html)를 참조하세요.

LangChain4j는 채팅 모델 사용을 위해 OpenAI와 4가지 다른 통합을 제공하며, 이것은 #1입니다:

- [OpenAI](/integrations/language-models/open-ai)는 OpenAI REST API의 사용자 정의 Java 구현을 사용하며, Quarkus(Quarkus REST 클라이언트 사용)와 Spring(Spring의 RestClient 사용)에서 가장 잘 작동합니다.
- [OpenAI Official SDK](/integrations/language-models/open-ai-official)는 공식 OpenAI Java SDK를 사용합니다.
- [Azure OpenAI](/integrations/language-models/azure-open-ai)는 Microsoft의 Azure SDK를 사용하며, 고급 Azure 인증 메커니즘을 포함한 Microsoft Java 스택을 사용하는 경우 가장 잘 작동합니다.
- [GitHub Models](/integrations/language-models/github-models)는 Azure AI Inference API를 사용하여 GitHub Models에 액세스합니다.

:::

## OpenAI 문서

- [OpenAI API 문서](https://platform.openai.com/docs/introduction)
- [OpenAI API 참조](https://platform.openai.com/docs/api-reference)

## Maven 의존성

### 일반 Java
```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai</artifactId>
    <version>1.6.0</version>
</dependency>
```

### Spring Boot
```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-spring-boot-starter</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```

## API 키

OpenAI 모델을 사용하려면 API 키가 필요합니다.
[여기](https://platform.openai.com/api-keys)에서 생성할 수 있습니다.

<details>
<summary>API 키가 없으면 어떻게 해야 하나요?</summary>

자체 OpenAI API 키가 없더라도 걱정하지 마세요.
데모 목적으로 무료로 제공하는 `demo` 키를 임시로 사용할 수 있습니다.
`demo` 키를 사용할 때는 OpenAI API에 대한 모든 요청이 우리 프록시를 거쳐야 하며,
프록시는 요청을 OpenAI API로 전달하기 전에 실제 키를 주입합니다.
우리는 어떤 방식으로든 귀하의 데이터를 수집하거나 사용하지 않습니다.
`demo` 키는 할당량이 있고 `gpt-4o-mini` 모델로 제한되며 데모 목적으로만 사용해야 합니다.

```java
OpenAiChatModel model = OpenAiChatModel.builder()
    .baseUrl("http://langchain4j.dev/demo/openai/v1")
    .apiKey("demo")
    .modelName("gpt-4o-mini")
    .build();
```
</details>

## `OpenAiChatModel` 생성

### 일반 Java
```java
ChatModel model = OpenAiChatModel.builder()
        .apiKey(System.getenv("OPENAI_API_KEY"))
        .modelName("gpt-4o-mini")
        .build();


// ChatRequestParameters 또는 OpenAiChatRequestParameters를 사용하여 기본 채팅 요청 매개변수를 지정할 수도 있습니다
ChatModel model = OpenAiChatModel.builder()
        .apiKey(System.getenv("OPENAI_API_KEY"))
        .defaultRequestParameters(OpenAiChatRequestParameters.builder()
                .modelName("gpt-4o-mini")
                .build())
        .build();
```
이렇게 하면 지정된 기본 매개변수로 `OpenAiChatModel` 인스턴스가 생성됩니다.

### Spring Boot
`application.properties`에 추가:
```properties
# 필수 프로퍼티:
langchain4j.open-ai.chat-model.api-key=${OPENAI_API_KEY}
langchain4j.open-ai.chat-model.model-name=gpt-4o-mini

# 선택적 프로퍼티:
langchain4j.open-ai.chat-model.base-url=...
langchain4j.open-ai.chat-model.custom-headers=...
langchain4j.open-ai.chat-model.frequency-penalty=...
langchain4j.open-ai.chat-model.log-requests=...
langchain4j.open-ai.chat-model.log-responses=...
langchain4j.open-ai.chat-model.logit-bias=...
langchain4j.open-ai.chat-model.max-retries=...
langchain4j.open-ai.chat-model.max-completion-tokens=...
langchain4j.open-ai.chat-model.max-tokens=...
langchain4j.open-ai.chat-model.metadata=...
langchain4j.open-ai.chat-model.organization-id=...
langchain4j.open-ai.chat-model.parallel-tool-calls=...
langchain4j.open-ai.chat-model.presence-penalty=...
langchain4j.open-ai.chat-model.project-id=...
langchain4j.open-ai.chat-model.reasoning-effort=...
langchain4j.open-ai.chat-model.response-format=...
langchain4j.open-ai.chat-model.return-thinking=...
langchain4j.open-ai.chat-model.seed=...
langchain4j.open-ai.chat-model.service-tier=...
langchain4j.open-ai.chat-model.stop=...
langchain4j.open-ai.chat-model.store=...
langchain4j.open-ai.chat-model.strict-schema=...
langchain4j.open-ai.chat-model.strict-tools=...
langchain4j.open-ai.chat-model.supported-capabilities=...
langchain4j.open-ai.chat-model.temperature=...
langchain4j.open-ai.chat-model.timeout=...
langchain4j.open-ai.chat-model.top-p=
langchain4j.open-ai.chat-model.user=...

# 선택적 프로퍼티: 사용자 정의 매개변수 (사용자 정의 key=value)
langchain4j.open-ai.chat-model.custom-parameters.<key>=<value>
```
위 매개변수의 대부분에 대한 설명은 [여기](https://platform.openai.com/docs/api-reference/chat/create)를 참조하세요.

이 구성은 `OpenAiChatModel` 빈을 생성하며,
[AI Service](https://docs.langchain4j.dev/tutorials/spring-boot-integration/#langchain4j-spring-boot-starter)에서 사용하거나
필요한 곳에 자동 주입할 수 있습니다. 예를 들어:

```java
@RestController
class ChatModelController {

    ChatModel chatModel;

    ChatModelController(ChatModel chatModel) {
        this.chatModel = chatModel;
    }

    @GetMapping("/model")
    public String model(@RequestParam(value = "message", defaultValue = "Hello") String message) {
        return chatModel.chat(message);
    }
}
```

## 구조화된 출력
[구조화된 출력](https://openai.com/index/introducing-structured-outputs-in-the-api/) 기능은
[도구](/tutorials/tools)와 [응답 형식](/tutorials/ai-services#json-mode) 모두에서 지원됩니다.

구조화된 출력에 대한 자세한 정보는 [여기](/tutorials/structured-outputs)를 참조하세요.

### 도구를 위한 구조화된 출력
도구에 대한 구조화된 출력 기능을 활성화하려면 모델을 빌드할 때 `.strictTools(true)`를 설정하세요:
```java
OpenAiChatModel.builder()
    ...
    .strictTools(true)
    .build(),
```
이렇게 하면 자동으로 모든 도구 매개변수가 필수(`required` in json schema)가 되고
json 스키마의 각 `object`에 대해 `additionalProperties=false`가 설정됩니다. 이는 현재 OpenAI 제한 사항 때문입니다.

### 응답 형식을 위한 구조화된 출력
AI Services를 사용할 때 응답 형식에 대한 구조화된 출력 기능을 활성화하려면
모델을 빌드할 때 `.supportedCapabilities(RESPONSE_FORMAT_JSON_SCHEMA)`와 `.strictJsonSchema(true)`를 설정하세요:
```java
OpenAiChatModel.builder()
    ...
    .supportedCapabilities(RESPONSE_FORMAT_JSON_SCHEMA)
    .strictJsonSchema(true)
    .build();
```
이 경우 AI Service는 주어진 POJO에서 자동으로 JSON 스키마를 생성하여 LLM에 전달합니다.

### 사고/추론
이 설정은 [DeepSeek](https://api-docs.deepseek.com/guides/reasoning_model)을 위한 것입니다.

`OpenAiChatModel` 또는 `OpenAiStreamingChatModel`을 빌드할 때 `returnThinking` 매개변수가 활성화되면,
DeepSeek API 응답의 `reasoning_content` 필드가 파싱되어
`AiMessage.thinking()` 내부에 반환됩니다.

`OpenAiStreamingChatModel`에서 `returnThinking` 매개변수가 활성화되면,
DeepSeek API가 `reasoning_content`를 스트리밍할 때
`StreamingChatResponseHandler.onPartialThinking()`과 `TokenStream.onPartialThinking()`
콜백이 호출됩니다.

사고를 구성하는 방법의 예시:
```java
ChatModel model = OpenAiChatModel.builder()
        .baseUrl("https://api.deepseek.com/v1")
        .apiKey(System.getenv("DEEPSEEK_API_KEY"))
        .modelName("deepseek-reasoner")
        .returnThinking(true)
        .build();
```

## `OpenAiStreamingChatModel` 생성

### 일반 Java
```java
StreamingChatModel model = OpenAiStreamingChatModel.builder()
        .apiKey(System.getenv("OPENAI_API_KEY"))
        .modelName("gpt-4o-mini")
        .build();

// ChatRequestParameters 또는 OpenAiChatRequestParameters를 사용하여 기본 채팅 요청 매개변수를 지정할 수도 있습니다
StreamingChatModel model = OpenAiStreamingChatModel.builder()
        .apiKey(System.getenv("OPENAI_API_KEY"))
        .defaultRequestParameters(OpenAiChatRequestParameters.builder()
                .modelName("gpt-4o-mini")
                .build())
        .build();
```

### Spring Boot
`application.properties`에 추가:
```properties
# 필수 프로퍼티:
langchain4j.open-ai.streaming-chat-model.api-key=${OPENAI_API_KEY}
langchain4j.open-ai.streaming-chat-model.model-name=gpt-4o-mini

# 선택적 프로퍼티:
langchain4j.open-ai.streaming-chat-model.base-url=...
langchain4j.open-ai.streaming-chat-model.custom-headers=...
langchain4j.open-ai.streaming-chat-model.frequency-penalty=...
langchain4j.open-ai.streaming-chat-model.log-requests=...
langchain4j.open-ai.streaming-chat-model.log-responses=...
langchain4j.open-ai.streaming-chat-model.logit-bias=...
langchain4j.open-ai.streaming-chat-model.max-retries=...
langchain4j.open-ai.streaming-chat-model.max-completion-tokens=...
langchain4j.open-ai.streaming-chat-model.max-tokens=...
langchain4j.open-ai.streaming-chat-model.metadata=...
langchain4j.open-ai.streaming-chat-model.organization-id=...
langchain4j.open-ai.streaming-chat-model.parallel-tool-calls=...
langchain4j.open-ai.streaming-chat-model.presence-penalty=...
langchain4j.open-ai.streaming-chat-model.project-id=...
langchain4j.open-ai.streaming-chat-model.reasoning-effort=...
langchain4j.open-ai.streaming-chat-model.response-format=...
langchain4j.open-ai.streaming-chat-model.return-thinking=...
langchain4j.open-ai.streaming-chat-model.seed=...
langchain4j.open-ai.streaming-chat-model.service-tier=...
langchain4j.open-ai.streaming-chat-model.stop=...
langchain4j.open-ai.streaming-chat-model.store=...
langchain4j.open-ai.streaming-chat-model.strict-schema=...
langchain4j.open-ai.streaming-chat-model.strict-tools=...
langchain4j.open-ai.streaming-chat-model.temperature=...
langchain4j.open-ai.streaming-chat-model.timeout=...
langchain4j.open-ai.streaming-chat-model.top-p=...
langchain4j.open-ai.streaming-chat-model.user=...

# 선택적 프로퍼티: 사용자 정의 매개변수 (사용자 정의 key=value)
langchain4j.open-ai.streaming-chat-model.custom-parameters.<key>=<value>
```


## `OpenAiModerationModel` 생성

### 일반 Java
```java
ModerationModel model = OpenAiModerationModel.builder()
        .apiKey(System.getenv("OPENAI_API_KEY"))
        .modelName("text-moderation-stable")
        .build();
```

### Spring Boot
`application.properties`에 추가:
```properties
# 필수 프로퍼티:
langchain4j.open-ai.moderation-model.api-key=${OPENAI_API_KEY}
langchain4j.open-ai.moderation-model.model-name=text-moderation-stable

# 선택적 프로퍼티:
langchain4j.open-ai.moderation-model.base-url=...
langchain4j.open-ai.moderation-model.custom-headers=...
langchain4j.open-ai.moderation-model.log-requests=...
langchain4j.open-ai.moderation-model.log-responses=...
langchain4j.open-ai.moderation-model.max-retries=...
langchain4j.open-ai.moderation-model.organization-id=...
langchain4j.open-ai.moderation-model.project-id=...
langchain4j.open-ai.moderation-model.timeout=...
```


## `OpenAiTokenCountEstimator` 생성

```java
TokenCountEstimator tokenCountEstimator = new OpenAiTokenCountEstimator("gpt-4o-mini");
```

## 사용자 정의 채팅 요청 매개변수 설정

`OpenAiChatModel`과 `OpenAiStreamingChatModel`을 사용할 때,
HTTP 요청의 JSON 본문 내에서 채팅 요청에 대한 사용자 정의 매개변수를 구성할 수 있습니다.
웹 검색을 활성화하는 방법의 예시:
```java
record ApproximateLocation(String city) {}
record UserLocation(String type, ApproximateLocation approximate) {}
record WebSearchOptions(UserLocation user_location) {}
WebSearchOptions webSearchOptions = new WebSearchOptions(new UserLocation("approximate", new ApproximateLocation("London")));
Map<String, Object> customParameters = Map.of("web_search_options", webSearchOptions);

ChatRequest chatRequest = ChatRequest.builder()
    .messages(UserMessage.from("어디서 좋은 커피를 살 수 있나요?"))
    .parameters(OpenAiChatRequestParameters.builder()
        .modelName("gpt-4o-mini-search-preview")
        .customParameters(customParameters)
        .build())
    .build();

ChatModel model = OpenAiChatModel.builder()
        .apiKey(System.getenv("OPENAI_API_KEY"))
        .logRequests(true)
        .build();

ChatResponse chatResponse = model.chat(chatRequest);
```

이렇게 하면 다음과 같은 본문을 가진 HTTP 요청이 생성됩니다:
```json
{
  "model" : "gpt-4o-mini-search-preview",
  "messages" : [ {
    "role" : "user",
    "content" : "어디서 좋은 커피를 살 수 있나요?"
  } ],
  "web_search_options" : {
    "user_location" : {
      "type" : "approximate",
      "approximate" : {
        "city" : "London"
      }
    }
  }
}
```

또는 사용자 정의 매개변수를 중첩된 맵 구조로 지정할 수도 있습니다:
```java
Map<String, Object> customParameters = Map.of(
    "web_search_options", Map.of(
        "user_location", Map.of(
            "type", "approximate",
            "approximate", Map.of("city", "London")
        )
    )
);
```

## 원시 HTTP 응답 및 Server-Sent Events (SSE) 액세스

`OpenAiChatModel`을 사용할 때 원시 HTTP 응답에 액세스할 수 있습니다:
```java
SuccessfulHttpResponse rawHttpResponse = ((OpenAiChatResponseMetadata) chatResponse.metadata()).rawHttpResponse();
System.out.println(rawHttpResponse.body());
System.out.println(rawHttpResponse.headers());
System.out.println(rawHttpResponse.statusCode());
```

`OpenAiStreamingChatModel`을 사용할 때 원시 Server-Sent Events에 액세스할 수 있습니다:
```java
List<ServerSentEvent> rawServerSentEvents = ((OpenAiChatResponseMetadata) chatResponse.metadata()).rawServerSentEvents();
System.out.println(rawServerSentEvents.get(0).data());
System.out.println(rawServerSentEvents.get(0).event());
```

## HTTP 클라이언트

### 일반 Java
`langchain4j-open-ai` 모듈을 사용할 때,
JDK의 `java.net.http.HttpClient`가 기본 HTTP 클라이언트로 사용됩니다.

이를 사용자 정의하거나 다른 HTTP 클라이언트를 선택하여 사용할 수 있습니다.
자세한 정보는 [여기](/tutorials/customizable-http-client)에서 확인할 수 있습니다.

### Spring Boot
`langchain4j-open-ai-spring-boot-starter` Spring Boot 스타터를 사용할 때,
Spring의 `RestClient`가 기본 HTTP 클라이언트로 사용됩니다.

이를 사용자 정의하거나 다른 HTTP 클라이언트를 선택하여 사용할 수 있습니다.
자세한 정보는 [여기](/tutorials/customizable-http-client)에서 확인할 수 있습니다.

## 예제
- [OpenAI 예제](https://github.com/langchain4j/langchain4j-examples/tree/main/open-ai-examples/src/main/java)
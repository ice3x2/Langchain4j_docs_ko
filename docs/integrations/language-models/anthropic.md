---
sidebar_position: 2
---

# Anthropic

- [Anthropic 문서](https://docs.anthropic.com/claude/docs)
- [Anthropic API 참조](https://docs.anthropic.com/claude/reference)

## Maven 의존성

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-anthropic</artifactId>
    <version>1.6.0</version>
</dependency>
```

## AnthropicChatModel

```java
AnthropicChatModel model = AnthropicChatModel.builder()
    .apiKey(System.getenv("ANTHROPIC_API_KEY"))
    .modelName(CLAUDE_3_5_SONNET_20240620)
    .build();
String answer = model.chat("'Hello World'라고 말해주세요");
System.out.println(answer);
```

### AnthropicChatModel 커스터마이징
```java
AnthropicChatModel model = AnthropicChatModel.builder()
    .httpClientBuilder(...)
    .baseUrl(...)
    .apiKey(...)
    .version(...)
    .beta(...)
    .modelName(...)
    .temperature(...)
    .topP(...)
    .topK(...)
    .maxTokens(...)
    .stopSequences(...)
    .toolSpecifications(...)
    .toolChoice(...)
    .toolChoiceName(...)
    .disableParallelToolUse(...)
    .cacheSystemMessages(...)
    .cacheTools(...)
    .thinkingType(...)
    .thinkingBudgetTokens(...)
    .returnThinking(...)
    .sendThinking(...)
    .timeout(...)
    .maxRetries(...)
    .logRequests(...)
    .logResponses(...)
    .listeners(...)
    .defaultRequestParameters(...)
    .userId(...)
    .build();
```
위 매개변수 중 일부에 대한 설명은 [여기](https://docs.anthropic.com/claude/reference/messages_post)를 참조하세요.

## AnthropicStreamingChatModel
```java
AnthropicStreamingChatModel model = AnthropicStreamingChatModel.builder()
    .apiKey(System.getenv("ANTHROPIC_API_KEY"))
    .modelName(CLAUDE_3_5_SONNET_20240620)
    .build();

model.chat("'Hello World'라고 말해주세요", new StreamingChatResponseHandler() {

    @Override
    public void onPartialResponse(String partialResponse) {
        // 이 메서드는 새로운 부분 응답이 사용 가능할 때 호출됩니다. 하나 이상의 토큰으로 구성될 수 있습니다.
    }

    @Override
    public void onCompleteResponse(ChatResponse completeResponse) {
        // 이 메서드는 모델이 응답을 완료했을 때 호출됩니다
    }

    @Override
    public void onError(Throwable error) {
        // 이 메서드는 오류가 발생했을 때 호출됩니다
    }
});
```

### AnthropicStreamingChatModel 커스터마이징

`AnthropicChatModel`과 동일합니다. 위를 참조하세요.

## 도구

Anthropic은 스트리밍 및 비스트리밍 모드 모두에서 [도구](/tutorials/tools)를 지원합니다.

도구에 대한 Anthropic 문서는 [여기](https://docs.anthropic.com/claude/docs/tool-use)에서 확인할 수 있습니다.


## 도구 선택

Anthropic의 [도구 선택](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/implement-tool-use#forcing-tool-use)
기능은 `toolChoice(ToolChoice)` 또는 `toolChoiceName(String)`을 설정하여
스트리밍 및 비스트리밍 상호작용 모두에서 사용할 수 있습니다.

## 병렬 도구 사용

기본적으로 Anthropic Claude는 사용자 쿼리에 답변하기 위해 여러 도구를 사용할 수 있지만,
`disableParallelToolUse(true)`를 설정하여 [병렬 도구](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/implement-tool-use#parallel-tool-use) 사용을 비활성화할 수 있습니다.

## 캐싱

`AnthropicChatModel`과 `AnthropicStreamingChatModel`은 시스템 메시지와 도구의 캐싱을 지원합니다.
캐싱은 기본적으로 비활성화되어 있습니다.
각각 `cacheSystemMessages`와 `cacheTools` 매개변수를 설정하여 활성화할 수 있습니다.

활성화하면 마지막 시스템 메시지와 도구에 각각 `cache_control` 블록이 추가됩니다.

캐싱을 사용하려면 `beta("prompt-caching-2024-07-31")`를 설정하세요.

`AnthropicChatModel`과 `AnthropicStreamingChatModel`은 응답으로 `AnthropicTokenUsage`를 반환하며,
여기에는 `cacheCreationInputTokens`와 `cacheReadInputTokens`가 포함됩니다.

캐싱에 대한 자세한 정보는 [여기](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching)에서 확인할 수 있습니다.

## Thinking

`AnthropicChatModel`과 `AnthropicStreamingChatModel` 모두
[thinking](https://docs.anthropic.com/en/docs/build-with-claude/extended-thinking) 기능을 지원합니다.

다음 매개변수로 제어됩니다:
- `thinkingType`과 `thinkingBudgetTokens`: thinking을 활성화합니다.
  자세한 내용은 [여기](https://docs.anthropic.com/en/docs/build-with-claude/extended-thinking)를 참조하세요.
- `returnThinking`: `AiMessage.thinking()` 내부에 thinking(사용 가능한 경우)을 반환할지 여부와
  `BedrockStreamingChatModel` 사용 시 `StreamingChatResponseHandler.onPartialThinking()` 및 `TokenStream.onPartialThinking()`
  콜백을 호출할지 여부를 제어합니다.
  기본적으로 비활성화되어 있습니다. 활성화하면 thinking 서명도 `AiMessage.attributes()` 내부에 저장되고 반환됩니다.
- `sendThinking`: 후속 요청에서 `AiMessage`에 저장된 thinking과 서명을 LLM에 전송할지 여부를 제어합니다.
기본적으로 활성화되어 있습니다.

thinking을 구성하는 방법의 예시입니다:
```java
ChatModel model = AnthropicChatModel.builder()
        .apiKey(System.getenv("ANTHROPIC_API_KEY"))
        .modelName(CLAUDE_3_7_SONNET_20250219)
        .thinkingType("enabled")
        .thinkingBudgetTokens(1024)
        .maxTokens(1024 + 100)
        .returnThinking(true)
        .sendThinking(true)
        .build();
```

## AnthropicTokenCountEstimator

```java
TokenCountEstimator tokenCountEstimator = AnthropicTokenCountEstimator.builder()
        .modelName(CLAUDE_3_OPUS_20240229)
        .apiKey(System.getenv("ANTHROPIC_API_KEY"))
        .logRequests(true)
        .logResponses(true)
        .build();

List<ChatMessage> messages = List.of(...);

int tokenCount = tokenCountEstimator.estimateTokenCountInMessages(messages);
```

## Quarkus

자세한 내용은 [여기](https://docs.quarkiverse.io/quarkus-langchain4j/dev/anthropic.html)를 참조하세요.

## Spring Boot

Anthropic용 Spring Boot 스타터를 가져옵니다:
```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-anthropic-spring-boot-starter</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```

`AnthropicChatModel` 빈을 구성합니다:
```
langchain4j.anthropic.chat-model.api-key = ${ANTHROPIC_API_KEY}
```

`AnthropicStreamingChatModel` 빈을 구성합니다:
```
langchain4j.anthropic.streaming-chat-model.api-key = ${ANTHROPIC_API_KEY}
```


## 예제

- [AnthropicChatModelTest](https://github.com/langchain4j/langchain4j-examples/blob/main/anthropic-examples/src/main/java/AnthropicChatModelTest.java)
- [AnthropicStreamingChatModelTest](https://github.com/langchain4j/langchain4j-examples/blob/main/anthropic-examples/src/main/java/AnthropicStreamingChatModelTest.java)
- [AnthropicToolsTest](https://github.com/langchain4j/langchain4j-examples/blob/main/anthropic-examples/src/main/java/AnthropicToolsTest.java)

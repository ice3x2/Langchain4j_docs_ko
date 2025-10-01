---
sidebar_position: 32
---

# 관찰 가능성

## AI Service 관찰 가능성

:::note
AI Service 관찰 가능성은 실험적 기능입니다. API와 동작이 향후 버전에서 변경될 수 있습니다.
:::

AI Service 관찰 가능성 메커니즘을 통해 사용자는 `AiService` 호출 중에 일어나는 일을 추적할 수 있습니다. 단일 호출에는 여러 LLM 호출이 포함될 수 있으며, 각각 성공하거나 실패할 수 있습니다. AI Service 관찰 가능성을 통해 사용자는 호출의 전체 시퀀스와 그 결과를 추적할 수 있습니다.

:::note
AI Service 관찰 가능성 기능은 [AI Services](/tutorials/ai-services)를 사용할 때만 사용 가능합니다. 이들은 `ChatModel`이나 `StreamingChatModel`에는 적용할 수 없는 상위 수준 구성요소입니다.
:::

이 구현은 원래 [Quarkus LangChain4j extension](https://docs.quarkiverse.io/quarkus-langchain4j/dev/)에서 구현되었으며 여기로 백포트되었습니다.

### 이벤트 유형

각 이벤트 유형에는 여러 호출에서 이벤트를 연관시키는 데 사용할 수 있는 고유 식별자가 있습니다.
각 이벤트 유형에는
[`InvocationContext`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/invocation/InvocationContext.java) 내에 캡슐화된 정보가 포함됩니다.

현재 사용 가능한 이벤트 유형은 다음과 같습니다:

| 이벤트 이름                                                                                                                                                                                          | 설명                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`AiServiceStartedEvent`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/event/AiServiceStartedEvent.java)                   | LLM 호출이 시작되었을 때 발생합니다.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| [`AiServiceResponseReceivedEvent`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/event/AiServiceResponseReceivedEvent.java) | LLM으로부터 응답을 받았을 때 발생합니다. 도구나 가드레일이 존재하는 경우 단일 AiService 호출 중에 여러 번 발생할 수 있다는 점이 중요합니다.<br/><br/> 시스템 메시지와 사용자 메시지 같은 정보를 포함합니다.<br/><br/>모든 호출이 이 이벤트를 받는 것은 아닙니다. 호출이 실패하면 대신 [`AiServiceErrorEvent`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/event/AiServiceErrorEvent.java)를 받습니다. |
| [`AiServiceErrorEvent`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/event/AiServiceErrorEvent.java)                       | LLM 호출이 실패했을 때 발생합니다. 실패는 네트워크 오류, AiService 사용 불가, 입력/출력 가드레일의 요청 차단 또는 기타 여러 이유로 인해 발생할 수 있습니다.<br/><br/>발생한 실패에 대한 정보를 포함합니다.                                                                                                                                                                                                                                                                                                                                           |
| [`AiServiceCompletedEvent`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/event/AiServiceCompletedEvent.java)               | LLM 호출이 성공적으로 완료되었을 때 발생합니다.<br/><br/>모든 호출이 이 이벤트를 받는 것은 아닙니다. 호출이 실패하면 대신 [`AiServiceErrorEvent`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/event/AiServiceErrorEvent.java)를 받습니다.<br/><br/>호출 결과에 대한 정보를 포함합니다.                                                                                                                              |
| [`ToolExecutedEvent`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/event/ToolExecutedEvent.java)                           | 도구 호출이 완료되었을 때 발생합니다. 단일 LLM 호출 내에서 여러 번 발생할 수 있다는 점이 중요합니다.<br/><br/>도구 요청과 결과에 대한 정보를 포함합니다.                                                                                                                                                                                                                                                                                                                                    |
| [`InputGuardrailExecutedEvent`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/event/InputGuardrailExecutedEvent.java)       | [입력 가드레일](https://docs.langchain4j.dev/tutorials/guardrails#input-guardrails) 검증이 실행되었을 때 발생합니다. 가드레일의 각 호출마다 이러한 이벤트 중 하나가 발생합니다.<br/><br/>개별 입력 가드레일에 대한 입력과 그 출력(즉, 성공했는지 실패했는지?)에 대한 정보를 포함합니다.                                                                                                                                                                                                            |
| [`OutputGuardrailExecutedEvent`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/event/OutputGuardrailExecutedEvent.java)     | [출력 가드레일](https://docs.langchain4j.dev/tutorials/guardrails#output-guardrails) 검증이 실행되었을 때 발생합니다. 가드레일의 각 호출마다 이러한 이벤트 중 하나가 발생합니다.<br/><br/>개별 출력 가드레일에 대한 입력과 그 출력(즉, 성공? 실패? 재시도? 재프롬프트?)에 대한 정보를 포함합니다.                                                                                                                                                                                                          |

### 이벤트 리스닝

각 [이벤트 유형](#이벤트-유형)에는 이벤트를 수신하기 위해 구현할 수 있는 고유한 리스너가 있습니다. 원하는 이벤트를 선택적으로 리스닝할 수 있습니다.

이벤트를 리스닝하려면, 리스닝하고자 하는 리스너 인터페이스를 구현하는 고유한 클래스를 만드세요. 사용 가능한 리스너 인터페이스는 다음과 같습니다:

| 리스너 이름                                                                                                                                                                                                          | 이벤트                                                                                                                                                                                               |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`AiServiceStartedListener`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/listener/AiServiceStartedListener.java)                   | [`AiServiceStartedEvent`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/event/AiServiceStartedEvent.java)                   |
| [`AiServiceResponseReceivedListener`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/listener/AiServiceResponseReceivedListener.java) | [`AiServiceResponseReceivedEvent`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/event/AiServiceResponseReceivedEvent.java) |
| [`AiServiceErrorListener`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/listener/AiServiceErrorListener.java)                       | [`AiServiceErrorEvent`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/event/AiServiceErrorEvent.java)                       |
| [`AiServiceCompletedListener`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/listener/AiServiceCompletedListener.java)               | [`AiServiceCompletedEvent`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/event/AiServiceCompletedEvent.java)               |
| [`ToolExecutedListener`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/listener/ToolExecutedListener.java)                           | [`ToolExecutedEvent`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/event/ToolExecutedEvent.java)                           |
| [`InputGuardrailExecutedListener`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/listener/InputGuardrailExecutedListener.java)       | [`InputGuardrailExecutedEvent`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/event/InputGuardrailExecutedEvent.java)       |
| [`OutputGuardrailExecutedListener`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/listener/OutputGuardrailExecutedListener.java)     | [`OutputGuardrailExecutedEvent`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/event/OutputGuardrailExecutedEvent.java)     |

리스너를 정의한 후, [AI Services](/tutorials/ai-services)를 생성할 때 등록하세요. [`AiServices` 클래스](https://github.com/langchain4j/langchain4j/blob/main/langchain4j/src/main/java/dev/langchain4j/service/AiServices.java)에는 다양한 `registerListener` 메서드 변형이 있습니다.

예를 들어, `AiServiceCompletedEvent`용 리스너를 만들고 등록하려면 다음과 같이 할 수 있습니다:

```java
import java.time.Instant;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

import dev.langchain4j.observability.api.AiServiceListenerRegistrar;
import dev.langchain4j.observability.api.event.AiServiceCompletedEvent;
import dev.langchain4j.observability.api.listener.AiServiceCompletedListener;
import dev.langchain4j.invocation.InvocationContext;

public class MyAiServiceCompletedListener implements AiServiceCompletedListener {
    @Override
    public void onEvent(AiServiceCompletedEvent event) {
        InvocationContext invocationContext = event.invocationContext();
        Optional<Object> result = event.result();

        // invocationId는 동일한 LLM 호출과 관련된 모든 이벤트에 대해 동일합니다
        UUID invocationId = invocationContext.invocationId();
        String aiServiceInterfaceName = invocationContext.interfaceName();
        String aiServiceMethodName = invocationContext.methodName();
        List<Object> aiServiceMethodArgs = invocationContext.methodArguments();
        Object chatMemoryId = invocationContext.chatMemoryId();
        Instant eventTimestamp = invocationContext.timestamp();

        // 데이터로 무언가를 수행합니다
    }
}

// AI Service를 생성할 때
MyAiServiceCompletedListener myListener = new MyAiServiceCompletedListener();

var myService = AiServices.builder(MyAiService.class)
        .chatModel(chatModel)  // .streamingChatModel(...)도 가능합니다
        .registerListener(myListener)
        .build();
```

### 사용자 정의 이벤트와 리스너 만들기

AI Service 관찰 가능성 기능은 확장 가능하도록 설계되었습니다. 사용자 정의 이벤트를 만들려면 [`AiServiceEvent`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/event/AiServiceEvent.java) 인터페이스를 구현하여 자체 이벤트를 정의할 수 있습니다.

그런 다음 [`AiServiceListener`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/listener/AiServiceListener.java) 인터페이스를 구현하여 자체 이벤트 리스너를 만듭니다.

이벤트와 리스너가 있으면 `AiServiceListenerRegistrar` 인스턴스를 얻고/관리하고 `fireEvent(event)` 메서드를 호출하여 이벤트를 발생시켜야 합니다.

이벤트가 발생하면 내장 이벤트와 마찬가지로 리스너를 만들고 등록할 수 있습니다.

### 확장 포인트

[`AiServiceListenerRegistrarFactory`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/spi/observability/AiServiceListenerRegistrarFactory.java)를 구현하고 [Java Service Provider Interface (Java SPI)](https://www.baeldung.com/java-spi)에 등록하여 사용자 정의 [`AiServiceListenerRegistrar`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/observability/api/AiServiceListenerRegistrar.java)를 만들 수도 있습니다.

이는 리스너 등록/등록 취소 방법 및/또는 이벤트 발생 방법을 관리하려는 경우 유용할 수 있습니다.

## Chat Model 관찰 가능성

`ChatModel`과 `StreamingChatModel`의 [특정](/integrations/language-models) 구현체
("Observability" 열 참조)는 다음과 같은 이벤트를 리스닝하기 위해 `ChatModelListener`를 구성할 수 있습니다:
- LLM에 대한 요청
- LLM으로부터의 응답
- 오류

이러한 이벤트에는 [OpenTelemetry Generative AI Semantic Conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/)에 설명된 대로
다양한 속성이 포함됩니다:
- 요청:
  - 메시지
  - 모델
  - Temperature
  - Top P
  - 최대 토큰
  - 도구
  - 응답 형식
  - 등
- 응답:
  - 어시스턴트 메시지
  - ID
  - 모델
  - 토큰 사용량
  - 완료 이유
  - 등

`ChatModelListener` 사용 예시입니다:
```java
ChatModelListener listener = new ChatModelListener() {

    @Override
    public void onRequest(ChatModelRequestContext requestContext) {
        ChatRequest chatRequest = requestContext.chatRequest();

        List<ChatMessage> messages = chatRequest.messages();
        System.out.println(messages);

        ChatRequestParameters parameters = chatRequest.parameters();
        System.out.println(parameters.modelName());
        System.out.println(parameters.temperature());
        System.out.println(parameters.topP());
        System.out.println(parameters.topK());
        System.out.println(parameters.frequencyPenalty());
        System.out.println(parameters.presencePenalty());
        System.out.println(parameters.maxOutputTokens());
        System.out.println(parameters.stopSequences());
        System.out.println(parameters.toolSpecifications());
        System.out.println(parameters.toolChoice());
        System.out.println(parameters.responseFormat());

        if (parameters instanceof OpenAiChatRequestParameters openAiParameters) {
            System.out.println(openAiParameters.maxCompletionTokens());
            System.out.println(openAiParameters.logitBias());
            System.out.println(openAiParameters.parallelToolCalls());
            System.out.println(openAiParameters.seed());
            System.out.println(openAiParameters.user());
            System.out.println(openAiParameters.store());
            System.out.println(openAiParameters.metadata());
            System.out.println(openAiParameters.serviceTier());
            System.out.println(openAiParameters.reasoningEffort());
        }

        System.out.println(requestContext.modelProvider());

        Map<Object, Object> attributes = requestContext.attributes();
        attributes.put("my-attribute", "my-value");
    }

    @Override
    public void onResponse(ChatModelResponseContext responseContext) {
        ChatResponse chatResponse = responseContext.chatResponse();

        AiMessage aiMessage = chatResponse.aiMessage();
        System.out.println(aiMessage);

        ChatResponseMetadata metadata = chatResponse.metadata();
        System.out.println(metadata.id());
        System.out.println(metadata.modelName());
        System.out.println(metadata.finishReason());

        if (metadata instanceof OpenAiChatResponseMetadata openAiMetadata) {
            System.out.println(openAiMetadata.created());
            System.out.println(openAiMetadata.serviceTier());
            System.out.println(openAiMetadata.systemFingerprint());
        }

        TokenUsage tokenUsage = metadata.tokenUsage();
        System.out.println(tokenUsage.inputTokenCount());
        System.out.println(tokenUsage.outputTokenCount());
        System.out.println(tokenUsage.totalTokenCount());
        if (tokenUsage instanceof OpenAiTokenUsage openAiTokenUsage) {
            System.out.println(openAiTokenUsage.inputTokensDetails().cachedTokens());
            System.out.println(openAiTokenUsage.outputTokensDetails().reasoningTokens());
        }

        ChatRequest chatRequest = responseContext.chatRequest();
        System.out.println(chatRequest);

        System.out.println(responseContext.modelProvider());

        Map<Object, Object> attributes = responseContext.attributes();
        System.out.println(attributes.get("my-attribute"));
    }

    @Override
    public void onError(ChatModelErrorContext errorContext) {
        Throwable error = errorContext.error();
        error.printStackTrace();

        ChatRequest chatRequest = errorContext.chatRequest();
        System.out.println(chatRequest);

        System.out.println(errorContext.modelProvider());

        Map<Object, Object> attributes = errorContext.attributes();
        System.out.println(attributes.get("my-attribute"));
    }
};

ChatModel model = OpenAiChatModel.builder()
        .apiKey(System.getenv("OPENAI_API_KEY"))
        .modelName(GPT_4_O_MINI)
        .listeners(List.of(listener))
        .build();

model.chat("Java에 대한 농담을 들려주세요");
```

`attributes` 맵을 사용하면 동일한 `ChatModelListener`의 `onRequest`, `onResponse`, `onError` 메서드 간에 정보를 전달할 수 있으며,
여러 `ChatModelListener` 간에도 정보를 전달할 수 있습니다.

### 리스너 작동 방식

- 리스너는 `List<ChatModelListener>`로 지정되며 반복 순서대로 호출됩니다.
- 리스너는 동기적으로 동일한 스레드에서 호출됩니다. 스트리밍 케이스에 대한 자세한 내용은 아래를 참조하세요.
  첫 번째 리스너가 반환될 때까지 두 번째 리스너는 호출되지 않습니다.
- `ChatModelListener.onRequest()` 메서드는 LLM 제공업체 API를 호출하기 직전에 호출됩니다.
- `ChatModelListener.onRequest()` 메서드는 요청당 한 번만 호출됩니다.
  LLM 제공업체 API를 호출하는 중에 오류가 발생하고 재시도가 발생하더라도
  `ChatModelListener.onRequest()`는 모든 재시도에 대해 호출되지 **_않습니다_**.
- `ChatModelListener.onResponse()` 메서드는 LLM 제공업체로부터 성공적인 응답을 받은 직후
  한 번만 호출됩니다.
- `ChatModelListener.onError()` 메서드는 한 번만 호출됩니다.
  LLM 제공업체 API를 호출하는 중에 오류가 발생하고 재시도가 발생하더라도
  `ChatModelListener.onError()`는 모든 재시도에 대해 호출되지 **_않습니다_**.
- `ChatModelListener` 메서드 중 하나에서 예외가 발생하면
  `WARN` 수준에서 로깅됩니다. 후속 리스너의 실행은 정상적으로 계속됩니다.
- `ChatModelRequestContext`, `ChatModelResponseContext`, `ChatModelErrorContext`를 통해 제공되는
  `ChatRequest`는 `ChatModel`에 구성된 기본 `ChatRequestParameters`와
  요청별 `ChatRequestParameters`가 병합된 최종 요청입니다.
- `StreamingChatModel`의 경우, `ChatModelListener.onResponse()`와 `ChatModelListener.onError()`는
  `ChatModelListener.onRequest()`와 다른 스레드에서 호출됩니다.
  스레드 컨텍스트는 현재 자동으로 전파되지 않으므로, `attributes` 맵을 사용하여
  `ChatModelListener.onRequest()`에서 `ChatModelListener.onResponse()` 또는 `ChatModelListener.onError()`로
  필요한 데이터를 전파할 수 있습니다.
- `StreamingChatModel`의 경우, `ChatModelListener.onResponse()`는
  `StreamingChatResponseHandler.onCompleteResponse()`가 호출되기 전에 호출됩니다. `ChatModelListener.onError()`는
  `StreamingChatResponseHandler.onError()`가 호출되기 전에 호출됩니다.


## Spring Boot 애플리케이션에서의 관찰 가능성

자세한 내용은 [여기](/tutorials/spring-boot-integration#observability)를 참조하세요.

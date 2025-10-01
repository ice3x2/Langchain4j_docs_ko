---
sidebar_position: 5
---

# 응답 스트리밍

:::note
이 페이지는 저수준 LLM API를 사용한 응답 스트리밍을 설명합니다.
고수준 LLM API는 [AI Services](/tutorials/ai-services#streaming)를 참조하세요.
:::

LLM은 한 번에 하나의 토큰씩 텍스트를 생성하므로, 많은 LLM 제공자는 전체 텍스트가 생성되기를 기다리는 대신
토큰 단위로 응답을 스트리밍하는 방법을 제공합니다.
이는 사용자가 알 수 없는 시간을 기다릴 필요가 없고
거의 즉시 응답을 읽기 시작할 수 있기 때문에 사용자 경험을 크게 향상시킵니다.

`ChatModel`과 `LanguageModel` 인터페이스에 대해 각각 대응하는
`StreamingChatModel`과 `StreamingLanguageModel` 인터페이스가 있습니다.
이들은 유사한 API를 가지지만 응답을 스트리밍할 수 있습니다.
이들은 `StreamingChatResponseHandler` 인터페이스의 구현을 인자로 받습니다.

```java
public interface StreamingChatResponseHandler {

    void onPartialResponse(String partialResponse);

    default void onPartialThinking(PartialThinking partialThinking) {}

    default void onPartialToolCall(PartialToolCall partialToolCall) {}

    default void onCompleteToolCall(CompleteToolCall completeToolCall) {}

    void onCompleteResponse(ChatResponse completeResponse);

    void onError(Throwable error);
}
```

`StreamingChatResponseHandler`를 구현하여 다음 이벤트에 대한 동작을 정의할 수 있습니다:
- 다음 부분 텍스트 응답이 생성될 때: `onPartialResponse(String)`가 호출됩니다.
LLM 제공자에 따라 부분 응답 텍스트는 단일 또는 여러 토큰으로 구성될 수 있습니다.
예를 들어, 토큰이 사용 가능해지는 즉시 UI로 직접 전송할 수 있습니다.
- 다음 부분 사고/추론 텍스트가 생성될 때: `onPartialThinking(PartialThinking)`가 호출됩니다.
LLM 제공자에 따라 부분 사고 텍스트는 단일 또는 여러 토큰으로 구성될 수 있습니다.
- 다음 [부분 도구 호출](/tutorials/tools#using-streamingchatmodel)이 생성될 때: `onPartialToolCall(PartialToolCall)`이 호출됩니다.
- LLM이 단일 도구 호출에 대한 스트리밍을 완료했을 때: `onCompleteToolCall(CompleteToolCall)`이 호출됩니다.
- LLM이 생성을 완료했을 때: `onCompleteResponse(ChatResponse)`가 호출됩니다.
`ChatResponse` 객체는 완전한 응답(`AiMessage`)과 `ChatResponseMetadata`를 포함합니다.
- 오류가 발생했을 때: `onError(Throwable error)`가 호출됩니다.

다음은 `StreamingChatModel`을 사용한 스트리밍 구현 예제입니다:
```java
StreamingChatModel model = OpenAiStreamingChatModel.builder()
    .apiKey(System.getenv("OPENAI_API_KEY"))
    .modelName(GPT_4_O_MINI)
    .build();

String userMessage = "농담 하나 해주세요";

model.chat(userMessage, new StreamingChatResponseHandler() {

    @Override
    public void onPartialResponse(String partialResponse) {
        System.out.println("onPartialResponse: " + partialResponse);
    }

    @Override
    public void onPartialThinking(PartialThinking partialThinking) {
        System.out.println("onPartialThinking: " + partialThinking);
    }

    @Override
    public void onPartialToolCall(PartialToolCall partialToolCall) {
        System.out.println("onPartialToolCall: " + partialToolCall);
    }

    @Override
    public void onCompleteToolCall(CompleteToolCall completeToolCall) {
        System.out.println("onCompleteToolCall: " + completeToolCall);
    }

    @Override
    public void onCompleteResponse(ChatResponse completeResponse) {
        System.out.println("onCompleteResponse: " + completeResponse);
    }

    @Override
    public void onError(Throwable error) {
        error.printStackTrace();
    }
});
```

응답을 스트리밍하는 더 간결한 방법은 `LambdaStreamingResponseHandler` 클래스를 사용하는 것입니다.
이 유틸리티 클래스는 람다 표현식을 사용하여 `StreamingChatResponseHandler`를 생성하는 정적 메서드를 제공합니다.
람다를 사용하여 응답을 스트리밍하는 방법은 매우 간단합니다.
부분 응답으로 무엇을 할지 정의하는 람다 표현식과 함께 `onPartialResponse()` 정적 메서드를 호출하면 됩니다:

```java
import static dev.langchain4j.model.LambdaStreamingResponseHandler.onPartialResponse;

model.chat("농담 하나 해주세요", onPartialResponse(System.out::print));
```

`onPartialResponseAndError()` 메서드를 사용하면 `onPartialResponse()`와 `onError()` 이벤트 모두에 대한 동작을 정의할 수 있습니다:

```java
import static dev.langchain4j.model.LambdaStreamingResponseHandler.onPartialResponseAndError;

model.chat("농담 하나 해주세요", onPartialResponseAndError(System.out::print, Throwable::printStackTrace));
```

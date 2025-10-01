---
sidebar_position: 2
---

# 채팅 및 언어 모델

:::note
이 페이지는 저수준 LLM API를 설명합니다.
고수준 LLM API는 [AI 서비스](/tutorials/ai-services)를 참조하세요.
:::

:::note
지원되는 모든 LLM은 [여기](/integrations/language-models)에서 확인할 수 있습니다.
:::

LLM은 현재 두 가지 API 유형으로 제공됩니다:
- `LanguageModel`. API가 매우 간단합니다 - 입력으로 `String`을 받고 출력으로 `String`을 반환합니다.
이 API는 이제 채팅 API(두 번째 API 유형)를 위해 사용되지 않게 되고 있습니다.
- `ChatModel`. 여러 `ChatMessage`를 입력으로 받아 하나의 `AiMessage`를 출력으로 반환합니다.
`ChatMessage`는 일반적으로 텍스트를 포함하지만, 일부 LLM은 다른 모달리티(예: 이미지, 오디오 등)도 지원합니다.
이러한 채팅 모델의 예로는 OpenAI의 `gpt-4o-mini`와 Google의 `gemini-1.5-pro`가 있습니다.

LangChain4j에서는 더 이상 `LanguageModel` 지원을 확장하지 않을 예정이므로,
모든 새로운 기능에서는 `ChatModel` API를 사용합니다.

`ChatModel`은 LangChain4j에서 LLM과 상호작용하는 저수준 API로, 가장 강력하고 유연한 기능을 제공합니다.
기본 사항을 다룬 후에 설명할 고수준 API([AI 서비스](/tutorials/ai-services))도 있습니다.

`ChatModel`과 `LanguageModel` 외에도 LangChain4j는 다음과 같은 모델 유형을 지원합니다:
- `EmbeddingModel` - 이 모델은 텍스트를 `Embedding`으로 변환할 수 있습니다.
- `ImageModel` - 이 모델은 `Image`를 생성하고 편집할 수 있습니다.
- `ModerationModel` - 이 모델은 텍스트에 유해한 콘텐츠가 포함되어 있는지 확인할 수 있습니다.
- `ScoringModel` - 이 모델은 쿼리에 대해 여러 텍스트 조각의 점수를 매기거나 순위를 매길 수 있으며,
본질적으로 각 텍스트 조각이 쿼리와 얼마나 관련이 있는지 결정합니다. 이는 [RAG](/tutorials/rag)에 유용합니다.
이러한 내용은 나중에 다룰 예정입니다.

이제 `ChatModel` API를 자세히 살펴보겠습니다.

```java
public interface ChatModel {

    String chat(String userMessage);

    ...
}
```
보시다시피, `String`을 입력으로 받아 `String`을 출력으로 반환하는 간단한 `chat` 메서드가 있습니다. 이는 `LanguageModel`과 유사합니다.
이것은 단순히 `String`을 `UserMessage`로 래핑할 필요 없이 빠르고 쉽게 테스트할 수 있도록 제공되는 편의 메서드입니다.

다음은 다른 채팅 API 메서드들입니다:
```java
    ...

    ChatResponse chat(ChatMessage... messages);

    ChatResponse chat(List<ChatMessage> messages);

    ...
```

이러한 버전의 `chat` 메서드는 하나 또는 여러 개의 `ChatMessage`를 입력으로 받습니다.
`ChatMessage`는 채팅 메시지를 나타내는 기본 인터페이스입니다.
다음 섹션에서 채팅 메시지에 대해 더 자세히 설명합니다.

요청을 커스터마이즈하려면 (예: 모델 이름, temperature, 도구, JSON 스키마 등 지정),
`chat(ChatRequest)` 메서드를 사용할 수 있습니다:
```java
    ...

    ChatResponse chat(ChatRequest chatRequest);

    ...
```

```java
ChatRequest chatRequest = ChatRequest.builder()
    .messages(...)
    .modelName(...)
    .temperature(...)
    .topP(...)
    .topK(...)
    .frequencyPenalty(...)
    .presencePenalty(...)
    .maxOutputTokens(...)
    .stopSequences(...)
    .toolSpecifications(...)
    .toolChoice(...)
    .responseFormat(...)
    .parameters(...) // 일반적인 매개변수나 프로바이더별 매개변수를 한 번에 설정할 수도 있습니다
    .build();

ChatResponse chatResponse = chatModel.chat(chatRequest);
```

### `ChatMessage`의 유형
현재 메시지의 각 "출처"에 대해 하나씩, 네 가지 유형의 채팅 메시지가 있습니다:

- `UserMessage`: 사용자가 보낸 메시지입니다.
사용자는 애플리케이션의 최종 사용자(사람)이거나 애플리케이션 자체일 수 있습니다.
LLM이 지원하는 모달리티에 따라 `UserMessage`는 텍스트(`String`)만 포함하거나
[다른 모달리티](/tutorials/chat-and-language-models#multimodality)를 포함할 수 있습니다.
- `AiMessage`: 전송된 메시지에 대한 응답으로 AI가 생성한 메시지입니다.
다음을 포함할 수 있습니다:
  - `text()`: 텍스트 콘텐츠
  - `thinking()`: 사고/추론 콘텐츠
  - `toolExecutionRequests()`: 도구 실행 요청. 도구는 [다른 섹션](/tutorials/tools)에서 살펴볼 예정입니다.
  - `attributes()`: 추가 속성, 일반적으로 프로바이더별 속성
- `ToolExecutionResultMessage`: `ToolExecutionRequest`의 결과입니다.
- `SystemMessage`: 시스템에서 보낸 메시지입니다.
일반적으로 개발자가 이 메시지의 내용을 정의해야 합니다.
보통 여기에 대화에서 LLM의 역할이 무엇인지,
어떻게 동작해야 하는지, 어떤 스타일로 답변해야 하는지 등의 지침을 작성합니다.
LLM은 다른 유형의 메시지보다 `SystemMessage`에 더 많은 주의를 기울이도록 훈련되어 있으므로,
주의가 필요하며, 최종 사용자에게 `SystemMessage`를 정의하거나 입력을 주입할 수 있는 자유로운 접근 권한을 주지 않는 것이 좋습니다.
일반적으로 대화의 시작 부분에 위치합니다.
- `CustomMessage`: 임의의 속성을 포함할 수 있는 사용자 정의 메시지입니다. 이 메시지 유형은
이를 지원하는 `ChatModel` 구현체에서만 사용할 수 있습니다(현재는 Ollama만 해당).

이제 모든 유형의 `ChatMessage`를 알았으니, 대화에서 이들을 어떻게 조합할 수 있는지 살펴보겠습니다.

가장 간단한 시나리오에서는 단일 `UserMessage` 인스턴스를 `chat` 메서드에 제공할 수 있습니다.
이는 `String`을 입력으로 받는 첫 번째 버전의 `chat` 메서드와 유사합니다.
여기서 주요 차이점은 이제 `String`이 아닌 `ChatResponse`를 반환한다는 것입니다.
`ChatResponse`는 `AiMessage` 외에도 `ChatResponseMetadata`를 포함합니다.
`ChatResponseMetadata`는 `TokenUsage`를 포함하며, 이는 입력
(generate 메서드에 제공한 모든 `ChatMessage`)이 포함한 토큰 수,
출력으로 생성된 토큰 수(`AiMessage` 내), 그리고 총합(입력 + 출력)에 대한 통계를 포함합니다.
이 정보는 LLM 호출 비용을 계산하는 데 필요합니다.
또한 `ChatResponseMetadata`는 `FinishReason`도 포함하며,
이는 생성이 중단된 다양한 이유를 나타내는 열거형입니다.
일반적으로 LLM이 스스로 생성을 중단하기로 결정한 경우 `FinishReason.STOP`이 됩니다.

내용에 따라 `UserMessage`를 만드는 여러 가지 방법이 있습니다.
가장 간단한 방법은 `new UserMessage("Hi")` 또는 `UserMessage.from("Hi")`입니다.

### 여러 개의 `ChatMessage`
왜 단일 메시지가 아닌 여러 `ChatMessage`를 입력으로 제공해야 할까요?
이는 LLM이 본질적으로 상태를 유지하지 않기 때문입니다. 즉, 대화 상태를 유지하지 않습니다.
따라서 다중 턴 대화를 지원하려면 대화 상태를 직접 관리해야 합니다.

챗봇을 구축한다고 가정해 보겠습니다. 사용자와 챗봇(AI) 간의 간단한 다중 턴 대화를 상상해보세요:
- 사용자: 안녕하세요, 제 이름은 Klaus입니다
- AI: 안녕하세요 Klaus, 어떻게 도와드릴까요?
- 사용자: 제 이름이 무엇인가요?
- AI: Klaus

`ChatModel`과의 상호작용은 다음과 같습니다:
```java
UserMessage firstUserMessage = UserMessage.from("안녕하세요, 제 이름은 Klaus입니다");
AiMessage firstAiMessage = model.chat(firstUserMessage).aiMessage(); // 안녕하세요 Klaus, 어떻게 도와드릴까요?
UserMessage secondUserMessage = UserMessage.from("제 이름이 무엇인가요?");
AiMessage secondAiMessage = model.chat(firstUserMessage, firstAiMessage, secondUserMessage).aiMessage(); // Klaus
```
보시다시피, `chat` 메서드의 두 번째 호출에서는 단일 `secondUserMessage`뿐만 아니라
대화의 이전 메시지들도 함께 제공합니다.

이러한 메시지를 수동으로 유지하고 관리하는 것은 번거롭습니다.
따라서 `ChatMemory`라는 개념이 존재하며, 이는 [다음 섹션](/tutorials/chat-memory)에서 살펴볼 예정입니다.

### 멀티모달

`UserMessage`는 텍스트뿐만 아니라 다른 유형의 콘텐츠도 포함할 수 있습니다.
`UserMessage`는 `List<Content> contents`를 포함합니다.
`Content`는 인터페이스이며 다음과 같은 구현체를 가지고 있습니다:
- `TextContent`
- `ImageContent`
- `AudioContent`
- `VideoContent`
- `PdfFileContent`

어떤 LLM 프로바이더가 어떤 모달리티를 지원하는지는 [여기](/integrations/language-models)의 비교 표에서 확인할 수 있습니다.

다음은 텍스트와 이미지를 모두 LLM에 전송하는 예제입니다:
```java
UserMessage userMessage = UserMessage.from(
    TextContent.from("다음 이미지를 설명해주세요"),
    ImageContent.from("https://example.com/cat.jpg")
);
ChatResponse response = model.chat(userMessage);
```

#### 텍스트 콘텐츠
`TextContent`는 일반 텍스트를 나타내는 가장 간단한 형태의 `Content`이며 단일 `String`을 래핑합니다.
`UserMessage.from(TextContent.from("안녕하세요!"))`는 `UserMessage.from("안녕하세요!")`와 동일합니다.

`UserMessage` 내에 하나 또는 여러 개의 `TextContent`를 제공할 수 있습니다:
```java
UserMessage userMessage = UserMessage.from(
    TextContent.from("안녕하세요!"),
    TextContent.from("어떻게 지내세요?")
);
```

#### 이미지 콘텐츠
LLM 프로바이더에 따라 `ImageContent`는 **원격** 이미지의 URL(위의 예제 참조)이나
Base64로 인코딩된 바이너리 데이터로부터 생성될 수 있습니다:
```java
byte[] imageBytes = readBytes("/home/me/cat.jpg");
String base64Data = Base64.getEncoder().encodeToString(imageBytes);
ImageContent imageContent = ImageContent.from(base64Data, "image/jpg");
UserMessage userMessage = UserMessage.from(imageContent);
```

모델이 이미지를 처리하는 방법을 제어하기 위해 `DetailLevel` 열거형(`LOW`/`HIGH`/`AUTO` 옵션 포함)을 지정할 수도 있습니다.
자세한 내용은 [여기](https://platform.openai.com/docs/guides/vision#low-or-high-fidelity-image-understanding)를 참조하세요.

#### 오디오 콘텐츠
`AudioContent`는 `ImageContent`와 유사하지만 오디오 콘텐츠를 나타냅니다.

#### 비디오 콘텐츠
`VideoContent`는 `ImageContent`와 유사하지만 비디오 콘텐츠를 나타냅니다.

#### PDF 파일 콘텐츠
`PdfFileContent`는 `ImageContent`와 유사하지만 PDF 파일의 바이너리 콘텐츠를 나타냅니다.

### Kotlin 확장

`ChatModel` [Kotlin 확장](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-kotlin/src/main/kotlin/dev/langchain4j/kotlin/model/chat/ChatModelExtensions.kt)은 Kotlin의 [코루틴](https://kotlinlang.org/docs/coroutines-guide.html) 기능을 활용하여 언어 모델과의 채팅 상호작용을 처리하는 비동기 메서드를 제공합니다. `chatAsync` 메서드는 `ChatRequest` 또는 `ChatRequest.Builder` 구성의 논블로킹 처리를 허용하며, 모델의 응답과 함께 `ChatResponse`를 반환합니다. 유사하게 `generateAsync`는 채팅 메시지로부터 응답의 비동기 생성을 처리합니다. 이러한 확장은 Kotlin 애플리케이션에서 채팅 요청 구축과 대화 처리를 효율적으로 단순화합니다. 이 메서드들은 실험적인 것으로 표시되어 있으며 시간이 지남에 따라 변경될 수 있습니다.

**`ChatModel.chatAsync(request: ChatRequest)`**: Kotlin 코루틴용으로 설계된 이 *비동기* 확장 함수는 `Dispatchers.IO`를 사용하여 코루틴 범위 내에서 동기 `chat` 메서드를 래핑합니다. 이는 애플리케이션 응답성을 유지하는 데 중요한 논블로킹 작업을 가능하게 합니다. 기존 동기 `chat`과의 충돌을 피하기 위해 특별히 `chatAsync`로 명명되었습니다. 함수 시그니처는 다음과 같습니다: `suspend fun ChatModel.chatAsync(request: ChatRequest): ChatResponse`. `suspend` 키워드는 이를 코루틴 함수로 지정합니다.

**`ChatModel.chat(block: ChatRequestBuilder.() -> Unit)`**: 이 `chat` 변형은 Kotlin의 타입 안전 빌더 DSL을 사용하여 더 간소화된 접근 방식을 제공합니다. 내부적으로 비동기 실행을 위해 `chatAsync`를 사용하면서 `ChatRequest` 객체 구성을 단순화합니다. 이 버전은 코루틴을 통해 간결성과 논블로킹 동작을 모두 제공합니다.

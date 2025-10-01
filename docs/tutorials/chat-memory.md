---
sidebar_position: 3
---

# 채팅 메모리

`ChatMessage`를 수동으로 유지하고 관리하는 것은 번거롭습니다.
따라서 LangChain4j는 여러 기본 구현체와 함께 `ChatMemory` 추상화를 제공합니다.

`ChatMemory`는 독립적인 저수준 컴포넌트로 사용하거나,
[AI 서비스](/tutorials/ai-services)와 같은 고수준 컴포넌트의 일부로 사용할 수 있습니다.

`ChatMemory`는 다음과 같은 추가 기능과 함께 `ChatMessage`들의 컨테이너(`List`로 지원됨) 역할을 합니다:
- 제거 정책
- 영속성
- `SystemMessage`의 특별 처리
- [도구](/tutorials/tools) 메시지의 특별 처리

## 메모리 vs 히스토리

"메모리"와 "히스토리"는 유사하지만 구별되는 개념입니다.
- 히스토리는 사용자와 AI 간의 **모든** 메시지를 **그대로** 보관합니다. 히스토리는 사용자가 UI에서 보는 것입니다. 실제로 말한 내용을 나타냅니다.
- 메모리는 LLM이 대화를 "기억"하는 것처럼 동작하도록 하기 위해 제공되는 **일부 정보**를 보관합니다.
메모리는 히스토리와 상당히 다릅니다. 사용된 메모리 알고리즘에 따라 다양한 방식으로 히스토리를 수정할 수 있습니다:
일부 메시지 제거, 여러 메시지 요약, 개별 메시지 요약, 메시지에서 중요하지 않은 세부사항 제거,
메시지에 추가 정보(예: RAG용) 또는 지침(예: 구조화된 출력용) 주입 등.

LangChain4j는 현재 "메모리"만 제공하며 "히스토리"는 제공하지 않습니다. 전체 히스토리를 유지해야 하는 경우 수동으로 처리하세요.

## 제거 정책

제거 정책은 여러 이유로 필요합니다:
- LLM의 컨텍스트 윈도우 내에 맞추기 위해. LLM이 한 번에 처리할 수 있는 토큰 수에는 제한이 있습니다.
어느 시점에서 대화가 이 한계를 초과할 수 있습니다. 이러한 경우 일부 메시지를 제거해야 합니다.
일반적으로 가장 오래된 메시지가 제거되지만, 필요한 경우 더 정교한 알고리즘을 구현할 수 있습니다.
- 비용을 제어하기 위해. 각 토큰에는 비용이 발생하므로 LLM에 대한 각 호출이 점진적으로 더 비싸집니다.
불필요한 메시지를 제거하면 비용이 절감됩니다.
- 지연 시간을 제어하기 위해. LLM에 더 많은 토큰이 전송될수록 처리 시간이 더 오래 걸립니다.

현재 LangChain4j는 2가지 기본 구현을 제공합니다:
- 더 간단한 `MessageWindowChatMemory`는 슬라이딩 윈도우로 작동하며,
  가장 최근의 `N`개 메시지를 유지하고 더 이상 맞지 않는 오래된 메시지를 제거합니다.
  그러나 각 메시지가 다양한 수의 토큰을 포함할 수 있기 때문에,
`MessageWindowChatMemory`는 주로 빠른 프로토타이핑에 유용합니다.
- 더 정교한 옵션인 `TokenWindowChatMemory`는
  슬라이딩 윈도우로 작동하지만 가장 최근의 `N`개 **토큰**을 유지하는 데 중점을 두며,
  필요에 따라 오래된 메시지를 제거합니다.
  메시지는 분할할 수 없습니다. 메시지가 맞지 않으면 완전히 제거됩니다.
  `TokenWindowChatMemory`는 각 `ChatMessage`의 토큰을 세기 위해 `TokenCountEstimator`가 필요합니다.

## 영속성

기본적으로 `ChatMemory` 구현체는 `ChatMessage`를 메모리에 저장합니다.

영속성이 필요한 경우, 사용자가 선택한 영속 저장소에 `ChatMessage`를 저장하기 위해
사용자 정의 `ChatMemoryStore`를 구현할 수 있습니다:
```java
class PersistentChatMemoryStore implements ChatMemoryStore {

        @Override
        public List<ChatMessage> getMessages(Object memoryId) {
          // TODO: 메모리 ID로 영속 저장소에서 모든 메시지를 가져오는 구현.
          // ChatMessageDeserializer.messageFromJson(String)과
          // ChatMessageDeserializer.messagesFromJson(String) 헬퍼 메서드를 사용하여
          // JSON에서 채팅 메시지를 쉽게 역직렬화할 수 있습니다.
        }

        @Override
        public void updateMessages(Object memoryId, List<ChatMessage> messages) {
            // TODO: 메모리 ID로 영속 저장소의 모든 메시지를 업데이트하는 구현.
            // ChatMessageSerializer.messageToJson(ChatMessage)과
            // ChatMessageSerializer.messagesToJson(List<ChatMessage>) 헬퍼 메서드를 사용하여
            // 채팅 메시지를 JSON으로 쉽게 직렬화할 수 있습니다.
        }

        @Override
        public void deleteMessages(Object memoryId) {
          // TODO: 메모리 ID로 영속 저장소의 모든 메시지를 삭제하는 구현.
        }
    }

ChatMemory chatMemory = MessageWindowChatMemory.builder()
        .id("12345")
        .maxMessages(10)
        .chatMemoryStore(new PersistentChatMemoryStore())
        .build();
```

`updateMessages()` 메서드는 새로운 `ChatMessage`가 `ChatMemory`에 추가될 때마다 호출됩니다.
이는 일반적으로 LLM과의 각 상호작용 중에 두 번 발생합니다:
새로운 `UserMessage`가 추가될 때 한 번, 새로운 `AiMessage`가 추가될 때 다시 한 번.
`updateMessages()` 메서드는 주어진 메모리 ID와 연관된 모든 메시지를 업데이트해야 합니다.
`ChatMessage`는 개별적으로 저장되거나(예: 메시지당 하나의 레코드/행/객체)
함께 저장될 수 있습니다(예: 전체 `ChatMemory`에 대해 하나의 레코드/행/객체).

:::note
`ChatMemory`에서 제거된 메시지는 `ChatMemoryStore`에서도 제거됩니다.
메시지가 제거되면, 제거된 메시지가 포함되지 않은 메시지 목록으로
`updateMessages()` 메서드가 호출됩니다.
:::

`getMessages()` 메서드는 `ChatMemory` 사용자가 모든 메시지를 요청할 때마다 호출됩니다.
이는 일반적으로 LLM과의 각 상호작용 중에 한 번 발생합니다.
`Object memoryId` 인수의 값은 `ChatMemory` 생성 시 지정된 `id`에 해당합니다.
여러 사용자 및/또는 대화를 구분하는 데 사용할 수 있습니다.
`getMessages()` 메서드는 주어진 메모리 ID와 연관된 모든 메시지를 반환해야 합니다.

`deleteMessages()` 메서드는 `ChatMemory.clear()`가 호출될 때마다 호출됩니다.
이 기능을 사용하지 않는 경우 이 메서드를 비워둘 수 있습니다.

## `SystemMessage`의 특별 처리

`SystemMessage`는 특별한 유형의 메시지이므로 다른 메시지 유형과 다르게 처리됩니다:
- 한 번 추가되면 `SystemMessage`는 항상 유지됩니다.
- 한 번에 하나의 `SystemMessage`만 보유할 수 있습니다.
- 동일한 내용의 새로운 `SystemMessage`가 추가되면 무시됩니다.
- 다른 내용의 새로운 `SystemMessage`가 추가되면 이전 것을 대체합니다.

## 도구 메시지의 특별 처리

`ToolExecutionRequest`를 포함하는 `AiMessage`가 제거되면,
일부 LLM 프로바이더(예: OpenAI)가 요청에서 고아 `ToolExecutionResultMessage`를
전송하는 것을 금지하므로 문제를 피하기 위해
다음의 고아 `ToolExecutionResultMessage`도 자동으로 제거됩니다.

## 예시
- `AiServices`와 함께:
  - [채팅 메모리](https://github.com/langchain4j/langchain4j-examples/blob/main/other-examples/src/main/java/ServiceWithMemoryExample.java)
  - [각 사용자별 개별 채팅 메모리](https://github.com/langchain4j/langchain4j-examples/blob/main/other-examples/src/main/java/ServiceWithMemoryForEachUserExample.java)
  - [영속 채팅 메모리](https://github.com/langchain4j/langchain4j-examples/blob/main/other-examples/src/main/java/ServiceWithPersistentMemoryExample.java)
  - [각 사용자별 영속 채팅 메모리](https://github.com/langchain4j/langchain4j-examples/blob/main/other-examples/src/main/java/ServiceWithPersistentMemoryForEachUserExample.java)
- 레거시 `Chain`과 함께:
  - [ConversationalChain과 채팅 메모리](https://github.com/langchain4j/langchain4j-examples/blob/main/other-examples/src/main/java/ChatMemoryExamples.java)
  - [ConversationalRetrievalChain과 채팅 메모리](https://github.com/langchain4j/langchain4j-examples/blob/main/other-examples/src/main/java/ChatWithDocumentsExamples.java)

## 관련 튜토리얼
- [LangChain4j ChatMemory를 사용한 생성형 AI 대화](https://www.sivalabs.in/generative-ai-conversations-using-langchain4j-chat-memory/) by [Siva](https://www.sivalabs.in/)

---
sidebar_position: 1
---

# Amazon Bedrock

## Maven 의존성

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-bedrock</artifactId>
    <version>1.6.0</version>
</dependency>
```

## AWS 자격 증명
Amazon Bedrock 모델을 사용하려면 AWS 자격 증명을 구성해야 합니다.
옵션 중 하나는 `AWS_ACCESS_KEY_ID` 및 `AWS_SECRET_ACCESS_KEY` 환경 변수를 설정하는 것입니다. 자세한 정보는 [여기](https://docs.aws.amazon.com/bedrock/latest/userguide/security-iam.html)에서 확인할 수 있습니다. 또는 API 키 인증을 위해 `AWS_BEARER_TOKEN_BEDROCK` 환경 변수를 로컬로 설정하세요. 추가 API 키 세부 사항은 [문서](https://docs.aws.amazon.com/bedrock/latest/userguide/api-keys.html)를 참조하세요.

## BedrockChatModel
:::note
가드레일은 현재 구현에서 지원되지 않습니다.
:::

지원되는 모델과 기능은 [여기](https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference-supported-models-features.html)에서 확인할 수 있습니다.

모델 ID는 [여기](https://docs.aws.amazon.com/bedrock/latest/userguide/models-supported.html)에서 확인할 수 있습니다.

### 구성
```java
ChatModel model = BedrockChatModel.builder()
        .client(BedrockRuntimeClient)
        .region(...)
        .modelId("us.amazon.nova-lite-v1:0")
        .returnThinking(...)
        .sendThinking(...)
        .timeout(...)
        .maxRetries(...)
        .logRequests(...)
        .logResponses(...)
        .listeners(...)
        .defaultRequestParameters(BedrockChatRequestParameters.builder()
                .modelName(...)
                .temperature(...)
                .topP(...)
                .maxOutputTokens(...)
                .stopSequences(...)
                .toolSpecifications(...)
                .toolChoice(...)
                .additionalModelRequestFields(...)
                .additionalModelRequestField(...)
                .enableReasoning(...)
                .promptCaching(...)
                .build())
        .build();
```

### 예제

- [BedrockChatModelExample](https://github.com/langchain4j/langchain4j-examples/blob/main/bedrock-examples/src/main/java/converse/BedrockChatModelExample.java)

## BedrockStreamingChatModel

:::note
가드레일은 현재 구현에서 지원되지 않습니다.
:::

지원되는 모델과 기능은 [여기](https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference-supported-models-features.html)에서 확인할 수 있습니다.

모델 ID는 [여기](https://docs.aws.amazon.com/bedrock/latest/userguide/models-supported.html)엑서 확인할 수 있습니다.

### 구성
```java
StreamingChatModel model = BedrockStreamingChatModel.builder()
        .client(BedrockRuntimeAsyncClient)
        .region(...)
        .modelId("us.amazon.nova-lite-v1:0")
        .returnThinking(...)
        .sendThinking(...)
        .timeout(...)
        .logRequests(...)
        .logResponses(...)
        .listeners(...)
        .defaultRequestParameters(BedrockChatRequestParameters.builder()
                .modelName(...)
                .temperature(...)
                .topP(...)
                .maxOutputTokens(...)
                .stopSequences(...)
                .toolSpecifications(...)
                .toolChoice(...)
                .additionalModelRequestFields(...)
                .additionalModelRequestField(...)
                .enableReasoning(...)
                .promptCaching(...)
                .build())
        .build();
```

### 예제

- [BedrockStreamingChatModelExample](https://github.com/langchain4j/langchain4j-examples/blob/main/bedrock-examples/src/main/java/converse/BedrockStreamingChatModelExample.java)


## 추가 모델 요청 필드

`BedrockChatRequestParameters`의 `additionalModelRequestFields` 필드는 `Map<String, Object>`입니다.
[여기](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_Converse.html#bedrock-runtime_Converse-request-additionalModelRequestFields)에 설명된 대로
일반 `InferenceConfiguration`에서 다루지 않는 특정 모델에 대한 추론 매개변수를 추가할 수 있습니다.


## 사고 / 추론

Claude 사고 프로세스를 활성화하려면 `BedrockChatRequestParameters`에서 `enableReasoning`을 호출하고
모델 빌드 시 `defaultRequestParameters`를 통해 설정하세요:
```java
BedrockChatRequestParameters parameters = BedrockChatRequestParameters.builder()
        .enableReasoning(1024) // 토큰 예산
        .build();

ChatModel model = BedrockChatModel.builder()
        .modelId("us.anthropic.claude-sonnet-4-20250514-v1:0")
        .defaultRequestParameters(parameters)
        .returnThinking(true)
        .sendThinking(true)
        .build();
```

다음 매개변수도 사고 동작을 제어합니다:
- `returnThinking`: `AiMessage.thinking()` 내부에 사고(사용 가능한 경우)를 반환할지 여부와
`BedrockStreamingChatModel` 사용 시 `StreamingChatResponseHandler.onPartialThinking()` 및 `TokenStream.onPartialThinking()`
콜백을 호출할지 여부를 제어합니다.
기본적으로 비활성화되어 있습니다. 활성화되면 사고 서명도 `AiMessage.attributes()` 내부에 저장되고 반환됩니다.
- `sendThinking`: 후속 요청에서 `AiMessage`에 저장된 사고와 서명을 LLM에 전송할지 여부를 제어합니다.
기본적으로 활성화되어 있습니다.

## 프롬프트 캐싱

AWS Bedrock은 유사한 프롬프트로 반복적인 API 호출을 할 때 성능을 향상시키고 비용을 줄이기 위한 프롬프트 캐싱을 지원합니다. 이 기능은 캐시된 콘텐츠에 대해 대기 시간을 최대 85%, 비용을 최대 90%까지 줄일 수 있습니다.

### 작동 방식

프롬프트 캐싱을 사용하면 대화에서 특정 지점을 캐시하도록 표시할 수 있습니다. 동일한 캐시된 콘텐츠로 후속 API 호출을 하면 Bedrock이 캐시된 부분을 재사용하여 처리 시간과 비용을 크게 줄일 수 있습니다. 캐시는 각 캐시 히트 시 재설정되는 5분 TTL(Time To Live)을 가지고 있습니다.

### 지원 모델

프롬프트 캐싱은 다음 모델에서 지원됩니다:
- Claude 3.5 Sonnet
- Claude 3.5 Haiku
- Claude 3.7 Sonnet
- Amazon Nova 모델

### 구성

프롬프트 캐싱을 활성화하려면 `BedrockChatRequestParameters`에서 `promptCaching()` 메서드를 사용하세요:

```java
import dev.langchain4j.model.bedrock.BedrockChatRequestParameters;
import dev.langchain4j.model.bedrock.BedrockCachePointPlacement;

BedrockChatRequestParameters params = BedrockChatRequestParameters.builder()
        .promptCaching(BedrockCachePointPlacement.AFTER_SYSTEM)
        .temperature(0.7)
        .maxOutputTokens(500)
        .build();

ChatModel model = BedrockChatModel.builder()
        .modelId("us.amazon.nova-micro-v1:0")
        .region(Region.US_EAST_1)
        .defaultRequestParameters(params)
        .build();
```

### 캐시 포인트 배치 옵션

`BedrockCachePointPlacement` 열거형은 대화에서 캐시 포인트를 배치할 위치에 대한 세 가지 옵션을 제공합니다:

- **`AFTER_SYSTEM`**: 시스템 메시지 뒤에 캐시 포인트를 배치합니다. 여러 대화에서 재사용하려는 일관된 시스템 프롬프트가 있을 때 이상적입니다.
- **`AFTER_USER_MESSAGE`**: 사용자 메시지 뒤에 캐시 포인트를 배치합니다. 동일하게 유지되는 표준 사용자 프롬프트나 컨텍스트가 있을 때 유용합니다.
- **`AFTER_TOOLS`**: 도구 정의 뒤에 캐시 포인트를 배치합니다. 캐시하려는 일관된 도구 세트가 있을 때 유익합니다.

### 예제

#### 시스템 메시지 캐싱을 사용한 기본 사용법

```java
// 시스템 메시지 후에 캐시하도록 프롬프트 캐싱 구성
BedrockChatRequestParameters params = BedrockChatRequestParameters.builder()
        .promptCaching(BedrockCachePointPlacement.AFTER_SYSTEM)
        .build();

ChatModel model = BedrockChatModel.builder()
        .modelId("us.anthropic.claude-3-7-sonnet-20250219-v1:0")
        .defaultRequestParameters(params)
        .build();

// 첫 번째 요청 - 캐시 설정
ChatRequest request1 = ChatRequest.builder()
        .messages(Arrays.asList(
                SystemMessage.from("당신은 Java 전문 지식을 가진 유용한 코딩 어시스턴트입니다."),
                UserMessage.from("의존성 주입이 무엇인가요?")
        ))
        .build();

ChatResponse response1 = model.chat(request1);

// 두 번째 요청 - 캐시된 시스템 메시지의 혜택을 받음
ChatRequest request2 = ChatRequest.builder()
        .messages(Arrays.asList(
                SystemMessage.from("당신은 Java 전문 지식을 가진 유용한 코딩 어시스턴트입니다."),
                UserMessage.from("싱글턴 패턴이 무엇인가요?")
        ))
        .build();

ChatResponse response2 = model.chat(request2); // 캐싱으로 인해 더 빠른 응답
```

#### 다른 기능과의 결합

프롬프트 캐싱은 추론과 같은 다른 Bedrock 기능과 결합할 수 있습니다:

```java
BedrockChatRequestParameters params = BedrockChatRequestParameters.builder()
        .promptCaching(BedrockCachePointPlacement.AFTER_SYSTEM)
        .enableReasoning(1000)  // 1000 토큰 예산으로 추론 활성화
        .temperature(0.3)
        .maxOutputTokens(2000)
        .build();

ChatModel model = BedrockChatModel.builder()
        .modelId("us.anthropic.claude-3-7-sonnet-20250219-v1:0")
        .defaultRequestParameters(params)
        .build();
```

### 모범 사례

1. **안정적인 콘텐츠 캐시**: 시스템 프롬프트, 도구 정의 또는 공통 컨텍스트와 같이 자주 변경되지 않는 콘텐츠에 캐싱을 사용하세요.
2. **적절한 배치 선택**:
   - 대화에서 시스템 프롬프트가 일관된 경우 `AFTER_SYSTEM` 사용
   - 안정적인 도구 정의 세트가 있을 때 `AFTER_TOOLS` 사용
   - 반복되는 사용자 컨텍스트가 있는 시나리오에서 `AFTER_USER_MESSAGE` 사용
3. **캐시 히트 모니터링**: 5분 TTL은 각 캐시 히트 시 재설정되므로, 동일한 캐시된 콘텐츠로 빈번한 요청을 하면 캐시가 유지됩니다.
4. **비용 최적화**: 캐싱은 반복적으로 사용되는 긴 시스템 프롬프트나 도구 정의에 특히 유익합니다.

### 추가 리소스

- [AWS Bedrock 프롬프트 캐싱 문서](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-caching.html)

---
sidebar_position: 22
---

# watsonx.ai

- [watsonx.ai API 참조](https://cloud.ibm.com/apidocs/watsonx-ai)
- [watsonx.ai Java SDK](https://github.com/IBM/watsonx-ai-java-sdk)

## Maven 의존성

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-watsonx</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```

## WatsonxChatModel

`WatsonxChatModel` 클래스를 사용하면 LangChain4j 내에 완전히 캡슐화된 `ChatModel` 인터페이스의 인스턴스를 생성할 수 있습니다.
인스턴스를 생성하려면 다음 필수 매개변수를 지정해야 합니다:

- `url(...)` – IBM Cloud 엔드포인트 URL (`String`, `URI`, 또는 `CloudRegion`으로);
- `apiKey(...)` – IBM Cloud IAM API 키;
- `projectId(...)` – IBM Cloud 프로젝트 ID (또는 `spaceId(...)` 사용);
- `modelName(...)` – 추론을 위한 파운데이션 모델 ID;

### 예제

```java
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.watsonx.WatsonxChatModel;
import com.ibm.watsonx.ai.CloudRegion;

ChatModel chatModel = WatsonxChatModel.builder()
    .url(CloudRegion.FRANKFURT)
    .apiKey("여러분의-api-키")
    .projectId("여러분의-프로젝트-id")
    .modelName("ibm/granite-3-3-8b-instruct")
    .temperature(0.7)
    .maxOutputTokens(0)
    .build();

String answer = chatModel.chat("watsonx.ai에서 인사드립니다");
System.out.println(answer);
```

### IBM Cloud API 키 생성 방법

[https://cloud.ibm.com/iam/apikeys](https://cloud.ibm.com/iam/apikeys)에서 **생성 +**를 클릭하여 API 키를 생성할 수 있습니다.

### 프로젝트 ID 찾는 방법

1. [https://dataplatform.cloud.ibm.com/projects/?context=wx](https://dataplatform.cloud.ibm.com/projects/?context=wx) 방문
2. 프로젝트 열기
3. **관리(Manage)** 탭으로 이동
4. **세부 정보(Details)** 섹션에서 **프로젝트 ID** 복사

### 모델 이름 찾는 방법

사용 가능한 파운데이션 모델 목록은 [여기](https://dataplatform.cloud.ibm.com/docs/content/wsj/analyze-data/fm-models.html?context=wx#ibm-provided)에서 확인할 수 있습니다.

## WatsonxStreamingChatModel

`WatsonxStreamingChatModel`은 LangChain4j 내에서 IBM watsonx.ai에 대한 스트리밍 지원을 제공합니다. 토큰이 생성될 때마다 처리하고 싶을 때 유용하며, 채팅 UI나 긴 텍스트 생성과 같은 실시간 애플리케이션에 이상적입니다.

스트리밍은 비스트리밍 [`WatsonxChatModel`](#watsonxchatmodel)과 동일한 구성 구조와 매개변수를 사용합니다. 주요 차이점은 응답이 핸들러 인터페이스를 통해 점진적으로 전달된다는 것입니다.

### 예제

```java
import dev.langchain4j.model.chat.StreamingChatModel;
import dev.langchain4j.model.chat.StreamingChatResponseHandler;
import dev.langchain4j.model.chat.ChatResponse;
import dev.langchain4j.model.watsonx.WatsonxStreamingChatModel;
import com.ibm.watsonx.ai.CloudRegion;

StreamingChatModel model = WatsonxStreamingChatModel.builder()
    .url(CloudRegion.FRANKFURT)
    .apiKey("여러분의-api-키")
    .projectId("여러분의-프로젝트-id")
    .modelName("ibm/granite-3-3-8b-instruct")
    .maxOutputTokens(0)
    .build();

model.chat("이탈리아의 수도는 무엇인가요?", new StreamingChatResponseHandler() {

    @Override
    public void onPartialResponse(String partialResponse) {
        System.out.println("부분 응답: " + partialResponse);
    }

    @Override
    public void onCompleteResponse(ChatResponse completeResponse) {
        System.out.println("전체 응답: " + completeResponse);
    }

    @Override
    public void onError(Throwable error) {
        error.printStackTrace();
    }
});
```

## 도구 통합

`WatsonxChatModel`과 `WatsonxStreamingChatModel` 모두 **LangChain4j 도구**를 지원하므로, 모델이 `@Tool`로 주석 처리된 Java 메서드를 호출할 수 있습니다.

다음은 동기 모델(`WatsonxChatModel`)을 사용한 예제이지만, 동일한 접근 방식이 스트리밍 변형에도 적용됩니다.

```java
static class Tools {

    @Tool
    LocalDate currentDate() {
        return LocalDate.now();
    }

    @Tool
    LocalTime currentTime() {
        return LocalTime.now();
    }
}

interface AiService {
    String chat(String userMessage);
}

ChatModel chatModel = WatsonxChatModel.builder()
    .url(CloudRegion.FRANKFURT)
    .apiKey("여러분의-api-키")
    .projectId("여러분의-프로젝트-id")
    .modelName("mistralai/mistral-small-3-1-24b-instruct-2503")
    .maxOutputTokens(0)
    .build();

AiService aiService = AiServices.builder(AiService.class)
        .chatModel(model)
        .tools(new Tools())
        .build();

String answer = aiService.chat("오늘 날짜는 무엇인가요?");
System.out.println(answer);
```

> **참고:** 선택한 모델이 도구 사용을 지원하는지 확인하세요.
---

## 사고/추론 출력 활성화

일부 파운데이션 모델은 응답에 "사고"/"추론" 단계를 포함할 수 있습니다.
`ExtractionTags`와 함께 `thinking(...)` 빌더 메서드를 사용하여 이 추론 콘텐츠를 최종 답변과 분리하여 캡처할 수 있습니다.

`ExtractionTags`는 모델 출력의 다른 부분을 추출하는 데 사용되는 XML 유사 태그를 정의합니다:

- **추론 태그**: 일반적으로 `<think>` — 모델의 내부 추론을 포함합니다.
- **응답 태그**: 일반적으로 `<response>` — 사용자 대면 답변을 포함합니다.

### 동작

- **두 태그** 모두 지정된 경우, 추론과 응답을 추출하는 데 직접 사용됩니다.
- **추론 태그만** 지정된 경우, 태그 외부의 모든 내용이 최종 응답으로 간주됩니다.

#### ChatModel 예제

```java
ChatModel chatModel = WatsonxChatModel.builder()
    .url(CloudRegion.FRANKFURT)
    .apiKey("여러분의-api-키")
    .projectId("여러분의-프로젝트-id")
    .modelName("ibm/granite-3-3-8b-instruct")
    .maxOutputTokens(0)
    .thinking(ExtractionTags.of("think", "response"))
    .build();

ChatResponse chatResponse = chatModel.chat(
    UserMessage.userMessage("하늘은 왜 파란색인가요?")
);

AiMessage aiMessage = chatResponse.aiMessage();

System.out.println(aiMessage.thinking());
System.out.println(aiMessage.text());
```

#### StreamingChatModel 예제

```java
StreamingChatModel model = WatsonxStreamingChatModel.builder()
    .url(CloudRegion.FRANKFURT)
    .apiKey("여러분의-api-키")
    .projectId("여러분의-프로젝트-id")
    .modelName("ibm/granite-3-3-8b-instruct")
    .maxOutputTokens(0)
    .thinking(ExtractionTags.of("think", "response"))
    .build();

List<ChatMessage> messages = List.of(
    UserMessage.userMessage("하늘은 왜 파란색인가요?")
);

ChatRequest chatRequest = ChatRequest.builder()
    .messages(messages)
    .maxOutputTokens(0)
    .build();

model.chat(chatRequest, new StreamingChatResponseHandler() {

    @Override
    public void onPartialResponse(String partialResponse) {
        ...
    }

    @Override
    public void onPartialThinking(PartialThinking partialThinking) {
        ...
    }

});
```

> **참고:** 선택한 모델이 추론에 대해 활성화되어 있는지 확인하세요.

## WatsonxEmbeddingModel

`WatsonxEmbeddingModel`을 사용하면 IBM watsonx.ai를 사용하여 임베딩을 생성하고 LangChain4j의 벡터 기반 작업(검색, 검색 증강 생성(RAG), 유사성 비교 등)과 통합할 수 있습니다.

LangChain4j `EmbeddingModel` 인터페이스를 구현합니다.

```java
EmbeddingModel embeddingModel = WatsonxEmbeddingModel.builder()
    .url(CloudRegion.FRANKFURT)
    .apiKey("여러분의-api-키")
    .projectId("여러분의-프로젝트-id")
    .modelName("ibm/granite-embedding-278m-multilingual")
    .build();

System.out.println(embeddingModel.embed("watsonx.ai에서 인사드립니다"));
```
> 🔗 [사용 가능한 임베딩 모델 ID 보기](https://dataplatform.cloud.ibm.com/docs/content/wsj/analyze-data/fm-models-embed.html?context=wx&audience=wdp#embed)

## WatsonxScoringModel

`WatsonxScoringModel`은 IBM watsonx.ai 리랭크(cross-encoder) 모델을 사용하여 `ScoringModel`의 LangChain4j 호환 구현을 제공합니다.

사용자 쿼리와 관련성에 따라 문서(또는 텍스트 세그먼트) 목록의 순위를 매기는 데 특히 유용합니다.

---

### 예제: LangChain4j 통합

```java
ScoringModel scoringModel = WatsonxScoringModel.builder()
    .url(CloudRegion.FRANKFURT)
    .apiKey("여러분의-api-키")
    .projectId("여러분의-프로젝트-id")
    .modelName("cross-encoder/ms-marco-minilm-l-12-v2")
    .build();

ScoringModel model = new WatsonxScoringModel(rerankService);

var scores = scoringModel.scoreAll(
    List.of(
        TextSegment.from("예제_1"),
        TextSegment.from("예제_2")
    ),
    "watsonx.ai에서 인사드립니다"
);

System.out.println(scores);
```

---

> 🔗 [사용 가능한 리랭크 모델 ID 보기](https://dataplatform.cloud.ibm.com/docs/content/wsj/analyze-data/fm-models-embed.html?context=wx&audience=wdp#rerank)

---

## Quarkus

자세한 내용은 [여기](https://docs.quarkiverse.io/quarkus-langchain4j/dev/watsonx-chat-model.html)를 참조하세요.

## 예제

- [WatsonxChatModelTest](https://github.com/langchain4j/langchain4j-examples/blob/main/watsonx-ai-examples/src/main/java/WatsonxChatModelTest.java)
- [WatsonxChatModelReasoningTest](https://github.com/langchain4j/langchain4j-examples/blob/main/watsonx-ai-examples/src/main/java/WatsonxChatModelReasoningTest.java)
- [WatsonxStreamingChatModelTest](https://github.com/langchain4j/langchain4j-examples/blob/main/watsonx-ai-examples/src/main/java/WatsonxStreamingChatModelTest.java)
- [WatsonxStreamingChatModelReasoningTest](https://github.com/langchain4j/langchain4j-examples/blob/main/watsonx-ai-examples/src/main/java/WatsonxStreamingChatModelTest.java)
- [WatsonxToolsTest](https://github.com/langchain4j/langchain4j-examples/blob/main/watsonx-ai-examples/src/main/java/WatsonxToolsTest.java)
- [WatsonxEmbeddingModelTest](https://github.com/langchain4j/langchain4j-examples/blob/main/watsonx-ai-examples/src/main/java/WatsonxEmbeddingModelTest.java)
- [WatsonxScoringModelTest](https://github.com/langchain4j/langchain4j-examples/blob/main/watsonx-ai-examples/src/main/java/WatsonxScoringModelTest.java)
- [WatsonxTokenCounterEstimatorTest](https://github.com/langchain4j/langchain4j-examples/blob/main/watsonx-ai-examples/src/main/java/WatsonxTokenCounterEstimatorTest.java)
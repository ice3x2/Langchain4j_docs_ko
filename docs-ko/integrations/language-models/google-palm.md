---
sidebar_position: 9
---

# Google Vertex AI PaLM 2

## 시작하기

시작하려면 [Vertex AI Gemini 통합 튜토리얼](/integrations/language-models/google-vertex-ai-gemini)의 `시작하기` 섹션에 설명된 단계를 따라
Google Cloud Platform 계정을 생성하고 Vertex AI API에 액세스할 수 있는 새 프로젝트를 설정하세요.

## 의존성 추가

프로젝트의 `pom.xml`에 다음 의존성을 추가하세요:

```xml
<dependency>
  <groupId>dev.langchain4j</groupId>
  <artifactId>langchain4j-vertex-ai</artifactId>
  <version>1.6.0-beta12</version>
</dependency>
```

또는 프로젝트의 `build.gradle`에 추가하세요:

```groovy
implementation 'dev.langchain4j:langchain4j-vertex-ai:1.6.0-beta12'
```

### 예제 코드 시도해보기:

[Vertex AI 임베딩 모델 사용 예제](https://github.com/langchain4j/langchain4j-examples/blob/main/other-examples/src/main/java/embedding/model/VertexAiEmbeddingModelExample.java)

`PROJECT_ID` 필드는 새 Google Cloud 프로젝트를 생성할 때 설정한 변수를 나타냅니다.

```java
import dev.langchain4j.data.message.AiMessage;
import dev.langchain4j.data.message.UserMessage;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.output.Response;
import dev.langchain4j.model.vertexai.VertexAiChatModel;

public class ChatModelExample {

    private static final String PROJECT_ID = "YOUR-PROJECT-ID";
    // `chat-bison`은 PaLM2 범용 채팅 모델을 의미합니다
    private static final String MODEL_NAME = "chat-bison";

    public static void main(String[] args) {
        ChatModel model = VertexAiChatModel.builder()
            .endpoint("us-central1-aiplatform.googleapis.com:443")
            .location("us-central1")
            .publisher("google")
            .project(PROJECT_ID)
            .modelName(MODEL_NAME)
            .temperature(0.0)
            .build();

        ChatResponse response = model.chat(
            UserMessage.from(
                "당신이 어떤 언어 모델인지 몇 문장으로 설명해주세요: \n" +
                "당신의 코드명이 무엇인지 몇 문장으로 설명해주세요: "
            )
        );
        System.out.println(response.aiMessage().text());

        // 저는 Google이 훈련한 대규모 언어 모델입니다.
        // 저는 방대한 텍스트와 코드 데이터세트로 훈련된
        //     트랜스포머 기반 언어 모델입니다.
        // 저는 인간 언어를 이해하고 생성할 수 있으며,
        //     다양한 프로그래밍 언어로 코드를 작성할 수도 있습니다.
        //
        // 제 코드명은 PaLM 2이며, 이는 Pathways Language Model 2의 약자입니다.

    }

}
```

### 사용 가능한 채팅 모델

채팅 모델은 멀티턴 채팅에 최적화되어 있으며, 모델이 채팅의 이전 메시지를 추적하고 이를 새로운 응답 생성의 컨텍스트로 사용합니다.

|모델 이름|설명| 속성                                                    |
|----------|-----------|---------------------------------------------------------------|
|chat-bison|멀티턴 대화 사용 사례에 파인 튜닝됨.| 최대 입력 토큰: 8192. 최대 출력 토큰: 2048       |
|chat-bison-32k|멀티턴 대화 사용 사례에 파인 튜닝됨.| 최대 토큰 (입력 + 출력): 32,768. 최대 출력 토큰: 8,192 |
|codechat-bison|코드 관련 질문을 돕는 챗봇 대화에 파인 튜닝된 모델.| 최대 입력 토큰: 6144. 최대 출력 토큰: 1024       |
|codechat-bison-32k|코드 관련 질문을 돕는 챗봇 대화에 파인 튜닝된 모델.| 최대 토큰 (입력 + 출력): 32,768. 최대 출력 토큰: 8,192 |

베어 모델 이름(예: `chat-bison`)을 사용하거나 `chat-bison@002`와 같은 안정 버전을 지정할 수 있습니다.

### 사용 가능한 텍스트 모델

텍스트 모델은 분류, 요약, 추출, 콘텐츠 생성 및 아이디어 도출과 같은 자연어 작업 수행에 최적화되어 있습니다.

`text-bison`, `text-bison-32k`, `text-unicorn`과 같은 텍스트 모델에는 `VertexAiLanguageModel` [클래스](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-vertex-ai/src/test/java/dev/langchain4j/model/vertexai/VertexAiLanguageModelIT.java)를 사용하세요.

## 참조

[Vertex AI PaLM 2 모델에 대한 Google Codelab](https://codelabs.developers.google.com/codelabs/genai-text-gen-java-palm-langchain4j)

[PaLM2 생성 모델](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/models#palm-models)

[모델 명명 설명](https://cloud.google.com/vertex-ai/generative-ai/docs/language-model-overview#model_naming_scheme)

[사용 가능한 PaLM 안정 버전](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versioning#palm-stable-versions-available)


## 예제

- [VertexAiChatModelIT](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-vertex-ai/src/test/java/dev/langchain4j/model/vertexai/VertexAiChatModelIT.java)
- [VertexAiLanguageModelIT](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-vertex-ai/src/test/java/dev/langchain4j/model/vertexai/VertexAiLanguageModelIT.java)

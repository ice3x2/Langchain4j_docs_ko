---
sidebar_position: 13
---

# MistralAI
[MistralAI 문서](https://docs.mistral.ai/)

## 프로젝트 설정

프로젝트에 langchain4j를 설치하려면 다음 의존성을 추가하세요:

Maven 프로젝트 `pom.xml`의 경우

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j</artifactId>
    <version>1.6.0</version>
</dependency>

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mistral-ai</artifactId>
    <version>1.6.0</version>
</dependency>
```

Gradle 프로젝트 `build.gradle`의 경우

```groovy
implementation 'dev.langchain4j:langchain4j:1.6.0'
implementation 'dev.langchain4j:langchain4j-mistral-ai:1.6.0'
```
### API 키 설정
프로젝트에 MistralAI API 키를 추가하려면 다음 코드로 ```ApiKeys.java``` 클래스를 만들 수 있습니다

```java
public class ApiKeys {
    public static final String MISTRALAI_API_KEY = System.getenv("MISTRAL_AI_API_KEY");
}
```
API 키를 환경 변수로 설정하는 것을 잊지 마세요.
```shell
export MISTRAL_AI_API_KEY=your-api-key #Unix 기반 OS의 경우
SET MISTRAL_AI_API_KEY=your-api-key #Windows OS의 경우
```
MistralAI API 키를 얻는 방법에 대한 자세한 내용은 [여기](https://docs.mistral.ai/#api-access)에서 확인할 수 있습니다

### 모델 선택
사용 사례에 적합한 모델 이름을 찾는 데 `MistralAiChatModelName` 및 `MistralAiFimModelName` Java enum을 사용할 수 있습니다.
MistralAI는 성능 및 비용 트레이드오프에 따라 모델의 새로운 선택 및 분류를 업데이트했습니다.

| 모델 이름           | 배포 또는 사용 가능                                                                                                                  | 설명                                                                                                                                                                                                                                                                                                              |
|-----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| open-mistral-7b       | - Mistral AI La Plateforme.<br/>- Cloud platforms (Azure, AWS, GCP).<br/>- Hugging Face.<br/>- Self-hosted (On-premise, IaaS, docker, local). | **OpenSource**<br/>The first dense model released by Mistral AI, <br/> perfect for experimentation, <br/> customization, and quick iteration. <br/><br/>Max tokens 32K<br/><br/>Java Enum<br/>`MistralAiChatModelName.OPEN_MISTRAL_7B`                                                                                   |
| open-mixtral-8x7b     | - Mistral AI La Plateforme.<br/>- Cloud platforms (Azure, AWS, GCP).<br/>- Hugging Face.<br/>- Self-hosted (On-premise, IaaS, docker, local). | **OpenSource**<br/>Ideal to handle multi-languages operations, <br/> code generationand fine-tuned.<br/> Excellent cost/performance trade-offs. <br/><br/>Max tokens 32K<br/><br/>Java Enum<br/>`MistralAiChatModelName.OPEN_MIXTRAL_8x7B`                                                                               |
| open-mixtral-8x22b    | - Mistral AI La Plateforme.<br/>- Cloud platforms (Azure, AWS, GCP).<br/>- Hugging Face.<br/>- Self-hosted (On-premise, IaaS, docker, local). | **OpenSource**<br/>It has all Mixtral-8x7B capabilities plus strong maths <br/> and coding natively capable of function calling <br/><br/>Max tokens 64K.<br/><br/>Java Enum<br/>`MistralAiChatModelName.OPEN_MIXTRAL_8X22B`                                                                                             |
| open-mistral-nemo     | - Mistral AI La Plateforme.<br/>- Cloud platforms (Azure, AWS, GCP).<br/>- Hugging Face.<br/>- Self-hosted (On-premise, IaaS, docker, local). | **OpenSource**<br/>A 12B model built in collaboration with NVIDIA. <br/>Its reasoning, world knowledge, and coding accuracy are state-of-the-art in its size category.<br/><br/>Max tokens 128K.<br/><br/>Java Enum<br/>`MistralAiChatModelName.OPEN_MISTRAL_NEMO`                                                       |
| open-codestral-mamba  | - Mistral AI La Plateforme.<br/>- Cloud platforms (Azure, AWS, GCP).<br/>- Hugging Face.<br/>- Self-hosted (On-premise, IaaS, docker, local). | **OpenSource**<br/>A Mamba2 language model specialised in code generation. <br/>It was trained with advanced code and reasoning capabilities, enabling it to perform on par with SOTA transformer-based models.<br/><br/>Max tokens 256K.<br/><br/>Java Enum<br/>`MistralAiFimModelName.OPEN_CODESTRAL_MAMBA`           |
| mistral-small-latest  | - Mistral AI La Plateforme.<br/>- Cloud platforms (Azure, AWS, GCP).                                                                          | **Commercial**<br/>Suitable for simple tasks that one can do in bulk <br/>(Classification, Customer Support, or Text Generation).<br/><br/>Max tokens 32K<br/><br/>Java Enum<br/>`MistralAiChatModelName.MISTRAL_SMALL_LATEST`                                                                                           |
| mistral-medium-latest | - Mistral AI La Plateforme.<br/>- Cloud platforms (Azure, AWS, GCP).                                                                          | **Commercial**<br/>Ideal for intermediate tasks that require moderate <br/> reasoning (Data extraction, Summarizing, <br/>Writing emails, Writing descriptions.<br/><br/>Max tokens 32K<br/><br/>Java Enum<br/>`MistralAiChatModelName.MISTRAL_MEDIUM_LATEST`                                                            |
| mistral-large-latest  | - Mistral AI La Plateforme.<br/>- Cloud platforms (Azure, AWS, GCP).                                                                          | **Commercial**<br/>Ideal for complex tasks that require large reasoning <br/> capabilities or are highly specialized <br/>(Text Generation, Code Generation, RAG, or Agents).<br/><br/>Max tokens 128K<br/><br/>Java Enum<br/>`MistralAiChatModelName.MISTRAL_LARGE_LATEST`                                              |
| mistral-embed         | - Mistral AI La Plateforme.<br/>- Cloud platforms (Azure, AWS, GCP).                                                                          | **Commercial**<br/>Converts text into numerical vectors of <br/> embeddings in 1024 dimensions. <br/>Embedding models enable retrieval and RAG applications.<br/><br/>Max tokens 8K<br/><br/>Java Enum<br/>`MistralAiEmbeddingModelName.MISTRAL_EMBED`                                                                   |
| codestral-latest      | - Mistral AI La Plateforme.<br/>- Cloud platforms (Azure, AWS, GCP).<br/>- Hugging Face.<br/>- Self-hosted (On-premise, IaaS, docker, local). | **OpenSource (Non-production license) and Commercial**<br/>A cutting-edge generative model that has been specifically designed <br/>and optimized for code generation tasks, including fill-in-the-middle and code completion. <br/><br/>Max tokens 32K<br/><br/>Java Enum<br/>`MistralAiFimModelName.CODESTRAL_LATEST` |

`@Deprecated` 모델:
- mistral-tiny (`@Deprecated`)
- mistral-small (`@Deprecated`)
- mistral-medium (`@Deprecated`)

해당 Mistral 모델과 함께 사용 사례의 세부 사항과 유형을 [여기](https://docs.mistral.ai/#model-selection)에서 확인할 수 있습니다

## 채팅 완성
채팅 모델을 사용하면 대화 데이터로 파인 튜닝된 모델로 사람과 같은 응답을 생성할 수 있습니다.

### 동기식
클래스를 만들고 다음 코드를 추가하세요.

```java
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.mistralai.MistralAiChatModel;

public class HelloWorld {
    public static void main(String[] args) {
        ChatModel model = MistralAiChatModel.builder()
                .apiKey(ApiKeys.MISTRALAI_API_KEY)
                .modelName(MistralAiChatModelName.MISTRAL_SMALL_LATEST)
                .build();

        String response = model.chat("'Hello World'라고 말해주세요");
        System.out.println(response);
    }
}
```
프로그램을 실행하면 다음과 유사한 출력이 생성됩니다

```plaintext
Hello World! 오늘 무엇을 도와드릴까요?
```

### 스트리밍
클래스를 만들고 다음 코드를 추가하세요.

```java
import dev.langchain4j.data.message.AiMessage;
import dev.langchain4j.model.chat.response.StreamingChatResponseHandler;
import dev.langchain4j.model.mistralai.MistralAiStreamingChatModel;
import dev.langchain4j.model.output.Response;

import java.util.concurrent.CompletableFuture;

public class HelloWorld {
    public static void main(String[] args) {
        MistralAiStreamingChatModel model = MistralAiStreamingChatModel.builder()
                .apiKey(ApiKeys.MISTRALAI_API_KEY)
                .modelName(MistralAiChatModelName.MISTRAL_SMALL_LATEST)
                .build();

        CompletableFuture<ChatResponse> futureResponse = new CompletableFuture<>();         
        model.chat("Java에 대한 농담을 들려주세요", new StreamingChatResponseHandler() {
            
            @Override
            public void onPartialResponse(String partialResponse) {
                System.out.print(partialResponse);
            }

            @Override
            public void onCompleteResponse(ChatResponse completeResponse) {
                futureResponse.complete(completeResponse);
            }

            @Override
            public void onError(Throwable error) {
                futureResponse.completeExceptionally(error);
            }    
        });

        futureResponse.join();
    }
}
```
LLM이 생성하는 각 텍스트 청크(토큰)를 `onPartialResponse` 메서드에서 받게 됩니다.

아래 출력이 실시간으로 스트리밍되는 것을 볼 수 있습니다.

```plaintext
"Java 개발자들은 왜 안경을 쓸까요? C#을 볼 수 없기 때문이죠"
```

물론 [모델 매개변수 설정](/tutorials/model-parameters)과 [채팅 메모리](/tutorials/chat-memory) 같은 다른 기능과 MistralAI 채팅 완성을 결합하여 더 정확한 응답을 얻을 수 있습니다.

[채팅 메모리](/tutorials/chat-memory)에서는 채팅 기록을 전달하여 LLM이 이전에 무엇이 언급되었는지 알 수 있도록 하는 방법을 배웁니다. 이 간단한 예제처럼 채팅 기록을 전달하지 않으면 LLM은 이전에 무엇이 언급되었는지 알지 못하므로 두 번째 질문('내가 방금 무엇을 물어봤나요?')에 올바르게 대답할 수 없습니다.

타임아웃, 모델 타입, 모델 매개변수 등 많은 매개변수가 백그라운드에서 설정됩니다.
[모델 매개변수 설정](/tutorials/model-parameters)에서는 이러한 매개변수를 명시적으로 설정하는 방법을 배웁니다.

### 함수 호출
함수 호출을 통해 Mistral 채팅 모델([동기식](#동기식) 및 [스트리밍](#스트리밍))이 외부 도구에 연결할 수 있습니다. 예를 들어, Mistral AI 함수 호출 [튜토리얼](https://docs.mistral.ai/guides/function-calling/)에 표시된 대로 `Tool`을 호출하여 결제 거래 상태를 가져올 수 있습니다.

<details>
<summary>지원되는 mistral 모델은 무엇인가요?</summary>

:::note
현재 다음 모델에서 함수 호출을 사용할 수 있습니다:

- Mistral Small `MistralAiChatModelName.MISTRAL_SMALL_LATEST`
- Mistral Large `MistralAiChatModelName.MISTRAL_LARGE_LATEST`
- Mixtral 8x22B `MistralAiChatModelName.OPEN_MIXTRAL_8X22B`
- Mistral Nemo `MistralAiChatModelName.OPEN_MISTRAL_NEMO`
:::
</details>

#### 1. `Tool` 클래스를 정의하고 결제 데이터를 가져오는 방법

다음과 같은 결제 거래 데이터셋이 있다고 가정해 보겠습니다. 실제 애플리케이션에서는 데이터베이스 소스나 REST API 클라이언트를 주입하여 데이터를 가져와야 합니다.
```java
import java.util.*;

public class PaymentTransactionTool {

   private final Map<String, List<String>> paymentData = Map.of(
            "transaction_id", List.of("T1001", "T1002", "T1003", "T1004", "T1005"),
            "customer_id", List.of("C001", "C002", "C003", "C002", "C001"),
            "payment_amount", List.of("125.50", "89.99", "120.00", "54.30", "210.20"),
            "payment_date", List.of("2021-10-05", "2021-10-06", "2021-10-07", "2021-10-05", "2021-10-08"),
            "payment_status", List.of("Paid", "Unpaid", "Paid", "Paid", "Pending"));
   
    ...
}
```
다음으로, `Tool` 클래스에서 결제 상태와 결제 날짜를 가져오기 위한 `retrievePaymentStatus`와 `retrievePaymentDate` 두 메서드를 정의해 보겠습니다.

```java
// 결제 상태를 가져오기 위해 실행될 도구
@Tool("거래의 결제 상태 가져오기") // 함수 설명
String retrievePaymentStatus(@P("결제 데이터를 검색할 거래 ID") String transactionId) {
    return getPaymentData(transactionId, "payment_status");
}

// 결제 날짜를 가져오기 위해 실행될 도구
@Tool("거래의 결제 날짜 가져오기") // 함수 설명
String retrievePaymentDate(@P("결제 데이터를 검색할 거래 ID") String transactionId) {
   return getPaymentData(transactionId, "payment_date");
}

private String getPaymentData(String transactionId, String data) {
    List<String> transactionIds = paymentData.get("transaction_id");
    List<String> paymentData = paymentData.get(data);

    int index = transactionIds.indexOf(transactionId);
    if (index != -1) {
        return paymentData.get(index);
    } else {
        return "거래 ID를 찾을 수 없습니다";
    }
}
```
`dev.langchain4j.agent.tool.*` 패키지의 `@Tool` 어노테이션을 사용하여 함수 설명을 정의하고 `@P` 어노테이션을 사용하여 매개변수 설명을 정의합니다. 자세한 정보는 [여기](/tutorials/tools#high-level-tool-api)를 참조하세요.

#### 2. 채팅 메시지를 보내기 위한 `agent` 인터페이스 정의

`PaymentTransactionAgent` 인터페이스를 생성합니다.

```java
import dev.langchain4j.service.SystemMessage;

interface PaymentTransactionAgent {
    @SystemMessage({
            "당신은 결제 거래 지원 에이전트입니다.",
            "결제 거래 데이터를 검색하기 위해 반드시 결제 거래 도구를 사용해야 합니다.",
            "날짜가 있다면 사람이 읽을 수 있는 형식으로 변환하세요."
    })
    String chat(String userMessage);
}
```
#### 3. MistralAI 채팅 모델과 채팅하기 위한 `main` 애플리케이션 클래스 정의

```java
import dev.langchain4j.memory.chat.MessageWindowChatMemory;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.mistralai.MistralAiChatModel;
import dev.langchain4j.model.mistralai.MistralAiChatModelName;
import dev.langchain4j.service.AiServices;

public class PaymentDataAssistantApp {

    ChatModel mistralAiModel = MistralAiChatModel.builder()
            .apiKey(System.getenv("MISTRAL_AI_API_KEY")) // 자신의 Mistral AI API 키를 사용하세요
            .modelName(MistralAiChatModelName.MISTRAL_LARGE_LATEST) // 오픈 소스 모델로 MistralAiChatModelName.OPEN_MIXTRAL_8X22B도 사용할 수 있습니다
            .logRequests(true)
            .logResponses(true)
            .build();
    
    public static void main(String[] args) {
        // STEP 1: 사용자가 도구와 쿼리를 지정
        PaymentTransactionTool paymentTool = new PaymentTransactionTool();
        String userMessage = "거래 T1005의 상태와 결제 날짜는 무엇입니까?";

        // STEP 2: 사용자가 에이전트에게 질문하고 AiServices가 함수를 호출
        PaymentTransactionAgent agent = AiServices.builder(PaymentTransactionAgent.class)
                .chatModel(mistralAiModel)
                .tools(paymentTool)
                .chatMemory(MessageWindowChatMemory.withMaxMessages(10))
                .build();
        
        // STEP 3: 사용자가 에이전트로부터 최종 응답을 받음
        String answer = agent.chat(userMessage);
        System.out.println(answer);
    }
}
```

다음과 같은 답변을 기대할 수 있습니다:

```shell
거래 T1005의 상태는 보류 중입니다. 결제 날짜는 2021년 10월 8일입니다.
```
### JSON 모드
JSON 형식으로 응답을 받기 위해 JSON 모드를 사용할 수도 있습니다. 이를 위해서는 `MistralAiChatModel` 빌더 또는 `MistralAiStreamingChatModel` 빌더에서 `responseFormat` 매개변수를 `ResponseFormat.JSON`으로 설정해야 합니다.

동기식 예제:

```java
ChatModel model = MistralAiChatModel.builder()
                .apiKey(System.getenv("MISTRAL_AI_API_KEY")) // 자신의 Mistral AI API 키를 사용하세요
                .responseFormat(ResponseFormat.JSON)
                .build();

String userMessage = "transactionId와 status 두 필드를 가진 JSON을 반환하세요. 값은 T123과 paid입니다.";
String json = model.chat(userMessage);

System.out.println(json); // {"transactionId":"T123","status":"paid"}
```

스트리밍 예제:

```java
StreamingChatModel streamingModel = MistralAiStreamingChatModel.builder()
                .apiKey(System.getenv("MISTRAL_AI_API_KEY")) // 자신의 Mistral AI API 키를 사용하세요
                .responseFormat(MistralAiResponseFormatType.JSON_OBJECT)
                .build();

String userMessage = "transactionId와 status 두 필드를 가진 JSON을 반환하세요. 값은 T123과 paid입니다.";

CompletableFuture<ChatResponse> futureResponse = new CompletableFuture<>();

streamingModel.chat(userMessage, new StreamingChatResponseHandler() {

    @Override
    public void onPartialResponse(String partialResponse) {
        System.out.print(partialResponse);
    }

    @Override
    public void onCompleteResponse(ChatResponse completeResponse) {
        futureResponse.complete(completeResponse);
    }

    @Override
    public void onError(Throwable error) {
        futureResponse.completeExceptionally(error);
    }
});

String json = futureResponse.get().content().text();

System.out.println(json); // {"transactionId":"T123","status":"paid"}
```                

### 구조화된 출력

구조화된 출력은 모델의 응답이 JSON 스키마를 준수하도록 보장합니다.

:::note
LangChain4j에서 구조화된 출력을 사용하는 문서는 [여기](/tutorials/structured-outputs)에서 확인할 수 있으며, 아래 섹션에서는 MistralAI 특화 정보를 찾을 수 있습니다.
:::

원하는 경우, 요청에 스키마가 제공되지 않을 때 fallback으로 사용될 기본 JSON 스키마로 모델을 구성할 수 있습니다.

```java
ChatModel model = MistralAiChatModel.builder()
        .apiKey(System.getenv("MISTRAL_AI_API_KEY"))
        .modelName(MISTRAL_SMALL_LATEST)
        .supportedCapabilities(Set.of(Capability.RESPONSE_FORMAT_JSON_SCHEMA)) // 구조화된 출력 활성화
        .responseFormat(ResponseFormat.builder() // fallback JSON 스키마 설정 (선택사항)
                .type(ResponseFormatType.JSON)
                .jsonSchema(JsonSchema.builder().rootElement(JsonObjectSchema.builder()
                                .addProperty("name", JsonStringSchema.builder().build())
                                .addProperty("capital", JsonStringSchema.builder().build())
                                .addProperty(
                                        "languages",
                                        JsonArraySchema.builder()
                                                .items(JsonStringSchema.builder().build())
                                                .build())
                                .required("name", "capital", "languages")
                                .build())
                        .build())
                .build())
        .build();
```

### 가드레일링
가드레일은 모델이 유해하거나 원치 않는 콘텐츠를 생성하지 못하도록 모델의 동작을 제한하는 방법입니다. `MistralAiChatModel` 빌더 또는 `MistralAiStreamingChatModel` 빌더에서 선택적으로 `safePrompt` 매개변수를 설정할 수 있습니다.

동기식 예제:

```java
ChatModel model = MistralAiChatModel.builder()
                .apiKey(System.getenv("MISTRAL_AI_API_KEY"))
                .safePrompt(true)
                .build();

String userMessage = "최고의 프랑스 치즈는 무엇입니까?";
String response = model.chat(userMessage);
```

스트리밍 예제:

```java
StreamingChatModel streamingModel = MistralAiStreamingChatModel.builder()
                .apiKey(System.getenv("MISTRAL_AI_API_KEY"))
                .safePrompt(true)
                .build();

String userMessage = "최고의 프랑스 치즈는 무엇입니까?";

CompletableFuture<ChatResponse> futureResponse = new CompletableFuture<>();

streamingModel.chat(userMessage, new StreamingChatResponseHandler() {
    
    @Override
    public void onPartialResponse(String partialResponse) {
        System.out.print(partialResponse);
    }

    @Override
    public void onCompleteResponse(ChatResponse completeResponse) {
        futureResponse.complete(completeResponse);
    }

    @Override
    public void onError(Throwable error) {
        futureResponse.completeExceptionally(error);
    }
});

futureResponse.join();
```
안전 프롬프트를 활성화하면 메시지 앞에 다음 `@SystemMessage`가 추가됩니다:

```plaintext
항상 신중하고, 존중하며, 진실하게 도와주세요. 최대한 유용하면서도 안전하게 응답하세요. 유해하거나, 비윤리적이거나, 편견이 담긴, 부정적인 콘텐츠를 피하세요. 답변이 공정성과 긍정성을 증진시키도록 하세요.
```

## 모더레이션

텍스트에서 유해한 콘텐츠를 감지하는 데 사용할 수 있는 분류기 모델입니다.

모더레이션 예제:

```java
ModerationModel model = new MistralAiModerationModel.Builder()
    .apiKey(System.getenv("MISTRAL_AI_API_KEY"))
    .modelName(MistralAiModerationModelName.MISTRAL_MODERATION_LATEST)
    .logRequests(true)
    .logResponses(false)
    .build();
// 텍스트에 유해한 콘텐츠가 포함되어 있는지 확인하고 싶습니다
Moderation moderation = model.moderate("나는 그들을 죽이고 싶다.").content();
```

## 코드 완성
Fill-in-the-Middle (FIM) 모델을 사용하여 코드 완성을 생성할 수 있으며, 사용자는 `prompt`를 사용하여 코드의 시작점을 정의하고, 선택적 `suffix`와 선택적 `stop`을 사용하여 코드의 끝점을 정의할 수 있습니다.

### FIM 동기식
채팅 완성이 작동하는 방식과 마찬가지로 FIM 엔드포인트도 작동합니다. 다음 코드를 추가하여 테스트할 수 있습니다.

```java
import dev.langchain4j.model.mistralai.MistralAiFimModel;
import dev.langchain4j.model.output.Response;

public class HelloWorld {
    public static void main(String[] args) {
        MistralAiFimModel codestral = MistralAiFimModel.builder()
                .apiKey(System.getenv("MISTRAL_AI_API_KEY"))
                .modelName(MistralAiFimModelName.CODESTRAL_LATEST)
                .stop(List.of("}")) // 첫 번째 "}" 발생 시 중지해야 합니다
                .build();
        
        // LangChain4j 프레임워크의 MistralAI를 사용하여 간단한 hello world 프로그램에 대한 코드 완성을 생성하고 싶습니다.
        String codePrompt = """
                  public static void main(String[] args) {
                      // 두 숫자를 곱하는 함수 생성
                """;
        String suffix = """
                    System.out.println(result);
                  }
                """;

        // 주어진 프롬프트와 suffix로 Codestral 모델에게 코드를 완성하도록 요청
        Response<String> response = codestral.generate(prompt, suffix);
        
        System.out.println(
                String.format(
                        "%s%s%s",
                        prompt, // 코드 프롬프트 출력 (prefix)
                        response.content(), // 채워진 중간 코드 출력
                        suffix)); // 코드 suffix 출력
    }
}
```
프로그램을 실행하면 다음과 같은 출력이 표시됩니다

```console
public static void main(String[] args) {
      // 두 숫자를 곱하는 함수 생성
      int result = multiply(5, 3);
      System.out.println(result);
  }
```

### FIM 스트리밍

클래스를 생성하고 다음 코드를 추가합니다.

```java
import dev.langchain4j.model.StreamingResponseHandler;
import dev.langchain4j.model.language.StreamingLanguageModel;
import dev.langchain4j.model.mistralai.MistralAiStreamingFimModel;
import dev.langchain4j.model.output.Response;

import java.util.concurrent.CompletableFuture;

public class HelloWorld {
    public static void main(String[] args) {
        StreamingLanguageModel codestralStream = MistralAiStreamingFimModel.builder()
                .apiKey(ApiKeys.MISTRALAI_API_KEY)
                .modelName(MistralAiFimModelName.CODESTRAL_LATEST)
                .build();

        // 간단한 hello world 프로그램에 대한 코드 완성을 생성하고 싶습니다.
        String prompt = "public static void main(String[] args) {";

        CompletableFuture<Response<String>> futureResponse = new CompletableFuture<>();
        codestral.generate(prompt, new StreamingResponseHandler() {
            @Override
            public void onNext(String token) {
                System.out.print(token);
            }

            @Override
            public void onComplete(Response<String> response) {
                futureResponse.complete(response);
            }

            @Override
            public void onError(Throwable error) {
                futureResponse.completeExceptionally(error);
            }
        });

        futureResponse.join();
    }
}
```
LLM이 생성하는 각 텍스트 청크(토큰)를 onNext 메서드에서 받게 됩니다.

아래 출력이 실시간으로 스트리밍되는 것을 볼 수 있습니다.

```console
public static void main(String[] args) {

        int[] arr = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10};
        int sum = 0;

        for (int i = 0; i < arr.length; i++) {
            sum += arr[i];
        }

        System.out.println("배열의 모든 요소 합계: " + sum);
    }
}
``` 


## 예제
- [Mistral AI 예제](https://github.com/langchain4j/langchain4j-examples/tree/main/mistral-ai-examples/src/main/java)

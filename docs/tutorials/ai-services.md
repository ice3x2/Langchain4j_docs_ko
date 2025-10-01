---
sidebar_position: 6
---

# AI 서비스

지금까지 `ChatModel`, `ChatMessage`, `ChatMemory` 등과 같은 저수준 컴포넌트들을 다뤄왔습니다.
이러한 수준에서 작업하는 것은 매우 유연하고 완전한 자유를 제공하지만, 많은 보일러플레이트 코드를 작성해야 합니다.
LLM 기반 애플리케이션은 일반적으로 단일 컴포넌트가 아닌 여러 컴포넌트가 함께 작동해야 하고
(예: 프롬프트 템플릿, 채팅 메모리, LLM, 출력 파서, RAG 컴포넌트: 임베딩 모델 및 스토어)
종종 여러 상호작용을 포함하므로, 이 모든 것을 조율하는 것은 더욱 번거로워집니다.

우리는 여러분이 저수준 구현 세부사항이 아닌 비즈니스 로직에 집중하기를 원합니다.
따라서 현재 LangChain4j에는 이를 도울 수 있는 두 가지 고수준 개념이 있습니다: AI 서비스와 체인.

## 체인 (레거시)

체인의 개념은 Python의 LangChain에서 유래했습니다 (LCEL 도입 이전).
챗봇, RAG 등 일반적인 사용 사례별로 `Chain`을 갖는다는 아이디어입니다.
체인은 여러 저수준 컴포넌트를 결합하고 그들 간의 상호작용을 조율합니다.
주요 문제는 무언가를 커스터마이즈해야 할 때 너무 경직되어 있다는 것입니다.
LangChain4j에는 두 개의 체인만 구현되어 있으며 (`ConversationalChain`과 `ConversationalRetrievalChain`),
현재로서는 더 추가할 계획이 없습니다.

## AI 서비스

우리는 Java에 맞춤화된 AI 서비스라는 또 다른 솔루션을 제안합니다.
이 아이디어는 LLM 및 다른 컴포넌트와의 상호작용의 복잡성을 간단한 API 뒤에 숨기는 것입니다.

이 접근 방식은 Spring Data JPA나 Retrofit과 매우 유사합니다: 원하는 API로 인터페이스를 선언적으로 정의하면,
LangChain4j가 이 인터페이스를 구현하는 객체(프록시)를 제공합니다.
AI 서비스를 애플리케이션의 서비스 계층 컴포넌트로 생각할 수 있습니다.
이것은 _AI_ 서비스를 제공합니다. 따라서 이런 이름이 붙었습니다.

AI 서비스는 가장 일반적인 작업을 처리합니다:
- LLM을 위한 입력 포맷팅
- LLM으로부터의 출력 파싱

또한 더 고급 기능도 지원합니다:
- 채팅 메모리
- 도구
- RAG

AI 서비스는 앞뒤 상호작용을 용이하게 하는 상태 유지 챗봇을 구축하는 데 사용될 수 있으며,
LLM에 대한 각 호출이 격리된 프로세스를 자동화하는 데에도 사용될 수 있습니다.

가장 간단한 AI 서비스를 살펴보겠습니다. 그 후에 더 복잡한 예제를 살펴보겠습니다.

## 가장 간단한 AI 서비스

먼저, `String`을 입력으로 받고 `String`을 반환하는 단일 메서드 `chat`을 가진 인터페이스를 정의합니다.
```java
interface Assistant {

    String chat(String userMessage);
}
```

그런 다음 저수준 컴포넌트를 생성합니다. 이 컴포넌트들은 AI 서비스 내부에서 사용됩니다.
이 경우, `ChatModel`만 필요합니다:
```java
ChatModel model = OpenAiChatModel.builder()
    .apiKey(System.getenv("OPENAI_API_KEY"))
    .modelName(GPT_4_O_MINI)
    .build();
```

마지막으로, `AiServices` 클래스를 사용하여 AI 서비스 인스턴스를 생성할 수 있습니다:
```java
Assistant assistant = AiServices.create(Assistant.class, model);
```
:::note
[Quarkus](https://docs.quarkiverse.io/quarkus-langchain4j/dev/ai-services.html)
및 [Spring Boot](/tutorials/spring-boot-integration#spring-boot-starter-for-declarative-ai-services) 애플리케이션에서는
자동 구성이 `Assistant` 빈 생성을 처리합니다.
즉, `AiServices.create(...)`를 호출할 필요가 없으며, 필요한 곳에서 `Assistant`를 간단히 주입/자동 연결할 수 있습니다.
:::

이제 `Assistant`를 사용할 수 있습니다:
```java
String answer = assistant.chat("Hello");
System.out.println(answer); // Hello, how can I help you?
```

## 어떻게 작동하나요?

저수준 컴포넌트와 함께 인터페이스의 `Class`를 `AiServices`에 제공하면,
`AiServices`가 이 인터페이스를 구현하는 프록시 객체를 생성합니다.
현재는 리플렉션을 사용하지만, 다른 대안도 고려하고 있습니다.
이 프록시 객체는 입력과 출력에 대한 모든 변환을 처리합니다.
이 경우 입력은 단일 `String`이지만, 우리는 `ChatMessage`를 입력으로 받는 `ChatModel`을 사용하고 있습니다.
따라서 `AiService`는 자동으로 이를 `UserMessage`로 변환하고 `ChatModel`을 호출합니다.
`chat` 메서드의 출력 타입이 `String`이므로, `ChatModel`이 `AiMessage`를 반환한 후,
이는 `chat` 메서드에서 반환되기 전에 `String`으로 변환됩니다.

## Quarkus 애플리케이션에서의 AI 서비스
[LangChain4j Quarkus extension](https://docs.quarkiverse.io/quarkus-langchain4j/dev/index.html)은
Quarkus 애플리케이션에서 AI 서비스 사용을 크게 단순화합니다.

자세한 정보는 [여기](https://docs.quarkiverse.io/quarkus-langchain4j/dev/ai-services.html)에서 확인할 수 있습니다.

## Spring Boot 애플리케이션에서의 AI 서비스
[LangChain4j Spring Boot starter](/tutorials/spring-boot-integration/#spring-boot-starter-for-declarative-ai-services)는
Spring Boot 애플리케이션에서 AI 서비스 사용을 크게 단순화합니다.

## @SystemMessage

이제 더 복잡한 예제를 살펴보겠습니다.
LLM이 속어를 사용하여 답변하도록 하겠습니다 😉

이는 일반적으로 `SystemMessage`에서 지침을 제공하여 달성됩니다.

```java
interface Friend {

    @SystemMessage("당신은 나의 좋은 친구입니다. 속어를 사용하여 대답하세요.")
    String chat(String userMessage);
}

Friend friend = AiServices.create(Friend.class, model);

String answer = friend.chat("Hello"); // Hey! What's up?
```

이 예제에서는 사용하려는 시스템 프롬프트 템플릿과 함께 `@SystemMessage` 어노테이션을 추가했습니다.
이는 내부적으로 `SystemMessage`로 변환되어 `UserMessage`와 함께 LLM으로 전송됩니다.

`@SystemMessage`는 리소스에서 프롬프트 템플릿을 로드할 수도 있습니다:
`@SystemMessage(fromResource = "my-prompt-template.txt")`

### 시스템 메시지 제공자
시스템 메시지는 시스템 메시지 제공자를 사용하여 동적으로 정의할 수도 있습니다:
```java
Friend friend = AiServices.builder(Friend.class)
    .chatModel(model)
    .systemMessageProvider(chatMemoryId -> "당신은 나의 좋은 친구입니다. 속어를 사용하여 대답하세요.")
    .build();
```
보시다시피, 채팅 메모리 ID (사용자 또는 대화)에 따라 다른 시스템 메시지를 제공할 수 있습니다.

## @UserMessage

이제 우리가 사용하는 모델이 시스템 메시지를 지원하지 않거나,
단순히 `UserMessage`를 그 목적으로 사용하고 싶다고 가정해 보겠습니다.
```java
interface Friend {

    @UserMessage("당신은 나의 좋은 친구입니다. 속어를 사용하여 대답하세요. {{it}}")
    String chat(String userMessage);
}

Friend friend = AiServices.create(Friend.class, model);

String answer = friend.chat("Hello"); // Hey! What's shakin'?
```
`@SystemMessage` 어노테이션을 `@UserMessage`로 교체하고
유일한 메서드 인수를 참조하는 변수 `it`을 포함하는 프롬프트 템플릿을 지정했습니다.

`String userMessage`에 `@V`로 어노테이션을 달고
프롬프트 템플릿 변수에 사용자 정의 이름을 할당할 수도 있습니다:
```java
interface Friend {

    @UserMessage("당신은 나의 좋은 친구입니다. 속어를 사용하여 대답하세요. {{message}}")
    String chat(@V("message") String userMessage);
}
```

:::note
LangChain4j를 Quarkus 또는 Spring Boot와 함께 사용할 때는 `@V`를 사용할 필요가 없습니다.
이 어노테이션은 Java 컴파일 중에 `-parameters` 옵션이 활성화되지 *않은* 경우에만 필요합니다.
:::

`@UserMessage`는 리소스에서 프롬프트 템플릿을 로드할 수도 있습니다:
`@UserMessage(fromResource = "my-prompt-template.txt")`

## 유효한 AI 서비스 메서드의 예시

다음은 유효한 AI 서비스 메서드의 몇 가지 예시입니다.

<details>
<summary>`UserMessage`</summary>

```java
String chat(String userMessage);

String chat(@UserMessage String userMessage);

String chat(@UserMessage String userMessage, @V("country") String country); // userMessage는 "{{country}}" 템플릿 변수를 포함

String chat(@UserMessage String userMessage, @UserMessage Content content); // content는 다음 중 하나가 될 수 있음: TextContent, ImageContent, AudioContent, VideoContent, PdfFileContent

String chat(@UserMessage String userMessage, @UserMessage ImageContent image); // 두 번째 인수는 다음 중 하나가 될 수 있음: TextContent, ImageContent, AudioContent, VideoContent, PdfFileContent

String chat(@UserMessage String userMessage, @UserMessage List<Content> contents);

String chat(@UserMessage String userMessage, @UserMessage List<ImageContent> images);

@UserMessage("독일의 수도는 무엇입니까?")
String chat();

@UserMessage("{{it}}의 수도는 무엇입니까?")
String chat(String country);

@UserMessage("{{country}}의 수도는 무엇입니까?")
String chat(@V("country") String country);

@UserMessage("{{country}}의 {{something}}은(는) 무엇입니까?")
String chat(@V("something") String something, @V("country") String country);

@UserMessage("{{country}}의 수도는 무엇입니까?")
String chat(String country); // Quarkus와 Spring Boot 애플리케이션에서만 작동
```
</details>

<details>
<summary>`SystemMessage`와 `UserMessage`</summary>

```java
@SystemMessage("국가 이름이 주어지면, 그 나라의 수도 이름을 답하세요")
String chat(String userMessage);

@SystemMessage("국가 이름이 주어지면, 그 나라의 수도 이름을 답하세요")
String chat(@UserMessage String userMessage);

@SystemMessage("국가 이름이 주어지면, {{answerInstructions}}")
String chat(@V("answerInstructions") String answerInstructions, @UserMessage String userMessage);

@SystemMessage("국가 이름이 주어지면, 그 나라의 수도 이름을 답하세요")
String chat(@UserMessage String userMessage, @V("country") String country); // userMessage는 "{{country}}" 템플릿 변수를 포함

@SystemMessage("국가 이름이 주어지면, {{answerInstructions}}")
String chat(@V("answerInstructions") String answerInstructions, @UserMessage String userMessage, @V("country") String country); // userMessage는 "{{country}}" 템플릿 변수를 포함

@SystemMessage("국가 이름이 주어지면, 그 나라의 수도 이름을 답하세요")
@UserMessage("독일")
String chat();

@SystemMessage("국가 이름이 주어지면, {{answerInstructions}}")
@UserMessage("독일")
String chat(@V("answerInstructions") String answerInstructions);

@SystemMessage("국가 이름이 주어지면, 그 나라의 수도 이름을 답하세요")
@UserMessage("{{it}}")
String chat(String country);

@SystemMessage("국가 이름이 주어지면, 그 나라의 수도 이름을 답하세요")
@UserMessage("{{country}}")
String chat(@V("country") String country);

@SystemMessage("국가 이름이 주어지면, {{answerInstructions}}")
@UserMessage("{{country}}")
String chat(@V("answerInstructions") String answerInstructions, @V("country") String country);
```
</details>

## 멀티모달

텍스트 콘텐츠 외에도,
AI 서비스 메서드는 하나 또는 여러 개의 `Content` 또는 `List<Content>` 인수를 받을 수 있습니다:

```java
String chat(@UserMessage String userMessage, @UserMessage Content content);

String chat(@UserMessage String userMessage, @UserMessage ImageContent image);

String chat(@UserMessage String userMessage, @UserMessage ImageContent image, @UserMessage AudioContent audio);

String chat(@UserMessage String userMessage, @UserMessage List<Content> contents);

String chat(@UserMessage String userMessage, @UserMessage List<ImageContent> images);
```

AI 서비스는 파라미터 선언 순서대로 모든 콘텐츠를 최종 `UserMessage`에 넣습니다.

사용 가능한 콘텐츠 유형에 대한 자세한 내용은 [Content API](/tutorials/chat-and-language-models#multimodality)를
확인하세요.


## 반환 타입

AI 서비스 메서드는 다음 타입 중 하나를 반환할 수 있습니다:
- `String` - 이 경우 LLM이 생성한 출력이 처리/파싱 없이 반환됩니다
- [구조화된 출력](/tutorials/structured-outputs#supported-types)이 지원하는 모든 타입 - 이 경우
AI 서비스는 반환하기 전에 LLM이 생성한 출력을 원하는 타입으로 파싱합니다

모든 타입은 AI 서비스 호출에 대한 추가 메타데이터를 얻기 위해 `Result<T>`로 추가로 래핑할 수 있습니다:
- `TokenUsage` - AI 서비스 호출 중 사용된 총 토큰 수. AI 서비스가 LLM에 여러 번 호출한 경우
(예: 도구가 실행되었기 때문에), 모든 호출의 토큰 사용량을 합산합니다.
- Sources - [RAG](/tutorials/ai-services#rag) 검색 중 검색된 `Content`들
- AI 서비스 호출 중 실행된 모든 [도구](/tutorials/ai-services#tools-function-calling) (요청과 결과 모두)
- 최종 채팅 응답의 `FinishReason`
- 모든 중간 `ChatResponse`들
- 최종 `ChatResponse`

예시:
```java
interface Assistant {

    @UserMessage("다음 주제에 대한 기사 개요를 생성하세요: {{it}}")
    Result<List<String>> generateOutlineFor(String topic);
}

Result<List<String>> result = assistant.generateOutlineFor("Java");

List<String> outline = result.content();
TokenUsage tokenUsage = result.tokenUsage();
List<Content> sources = result.sources();
List<ToolExecution> toolExecutions = result.toolExecutions();
FinishReason finishReason = result.finishReason();
```

## 구조화된 출력

LLM으로부터 구조화된 출력(예: `String` 내부의 구조화되지 않은 텍스트가 아닌 복잡한 Java 객체)을
받고 싶다면, AI 서비스 메서드의 반환 타입을 `String`에서 다른 타입으로 변경할 수 있습니다.

:::note
구조화된 출력에 대한 자세한 정보는 [여기](/tutorials/structured-outputs)에서 찾을 수 있습니다.
:::

몇 가지 예시:

### 반환 타입으로 `boolean`

```java
interface SentimentAnalyzer {

    @UserMessage("{{it}}이(가) 긍정적인 감정을 가지고 있습니까?")
    boolean isPositive(String text);

}

SentimentAnalyzer sentimentAnalyzer = AiServices.create(SentimentAnalyzer.class, model);

boolean positive = sentimentAnalyzer.isPositive("It's wonderful!");
// true
```

### 반환 타입으로 `Enum`
```java
enum Priority {
    CRITICAL, HIGH, LOW
}

interface PriorityAnalyzer {

    @UserMessage("다음 이슈의 우선순위를 분석하세요: {{it}}")
    Priority analyzePriority(String issueDescription);
}

PriorityAnalyzer priorityAnalyzer = AiServices.create(PriorityAnalyzer.class, model);

Priority priority = priorityAnalyzer.analyzePriority("주 결제 게이트웨이가 다운되어 고객이 거래를 처리할 수 없습니다.");
// CRITICAL
```

### 반환 타입으로 POJO
```java
class Person {

    @Description("사람의 이름") // LLM이 더 잘 이해할 수 있도록 선택적 설명을 추가할 수 있습니다
    String firstName;
    String lastName;
    LocalDate birthDate;
    Address address;
}

@Description("주소") // LLM이 더 잘 이해할 수 있도록 선택적 설명을 추가할 수 있습니다
class Address {
    String street;
    Integer streetNumber;
    String city;
}

interface PersonExtractor {

    @UserMessage("{{it}}에서 사람에 대한 정보를 추출하세요")
    Person extractPersonFrom(String text);
}

PersonExtractor personExtractor = AiServices.create(PersonExtractor.class, model);

String text = """
            1968년, 독립기념일의 메아리가 사라져가는 가운데,
            John이라는 아이가 고요한 저녁 하늘 아래 태어났습니다.
            Doe라는 성을 가진 이 신생아는 새로운 여정의 시작을 알렸습니다.
            그는 Springfield 중심부에 자리 잡은
            345 Whispering Pines Avenue라는
            교외의 꿈과 열망의 부드러운 윙윙거림이 울려 퍼지는 아늑한 거리에서 세상에 환영받았습니다.
            """;

Person person = personExtractor.extractPersonFrom(text);

System.out.println(person); // Person { firstName = "John", lastName = "Doe", birthDate = 1968-07-04, address = Address { ... } }
```

## JSON 모드

사용자 정의 POJO를 추출할 때 (실제로는 JSON이며, 이후 POJO로 파싱됨),
모델 구성에서 "JSON 모드"를 활성화하는 것이 좋습니다.
이렇게 하면 LLM이 유효한 JSON으로 응답하도록 강제됩니다.

:::note
JSON 모드와 도구/함수 호출은 유사한 기능이지만
다른 API를 가지며 서로 다른 목적으로 사용됩니다.

JSON 모드는 LLM으로부터 _항상_ 구조화된 형식(유효한 JSON)으로 응답이 필요할 때 유용합니다.
또한 일반적으로 상태/메모리가 필요하지 않으므로, LLM과의 각 상호작용이 다른 것들과 독립적입니다.
예를 들어, 텍스트에서 정보를 추출하고 싶을 수 있습니다. 이 텍스트에서 언급된 사람들의 목록이나
자유 형식의 제품 리뷰를 `String productName`, `Sentiment sentiment`, `List<String> claimedProblems` 등과 같은
필드를 가진 구조화된 형식으로 변환하는 것입니다.

반면, 도구/함수는 LLM이 일부 작업을 수행할 수 있어야 할 때 유용합니다
(예: 데이터베이스 조회, 웹 검색, 사용자 예약 취소 등).
이 경우, 예상되는 JSON 스키마와 함께 도구 목록이 LLM에 제공되며, LLM은 사용자 요청을 만족시키기 위해
그 중 어떤 것을 호출할지 자율적으로 결정합니다.

이전에는 함수 호출이 종종 구조화된 데이터 추출에 사용되었지만,
이제 이 목적에 더 적합한 JSON 모드 기능이 있습니다.
:::

JSON 모드를 활성화하는 방법은 다음과 같습니다:

- For OpenAI:
  - For newer models that support [Structured Outputs](https://openai.com/index/introducing-structured-outputs-in-the-api/) (e.g., `gpt-4o-mini`, `gpt-4o-2024-08-06`):
    ```java
    OpenAiChatModel.builder()
        ...
        .supportedCapabilities(RESPONSE_FORMAT_JSON_SCHEMA)
        .strictJsonSchema(true)
        .build();
    ```
    See more details [here](/integrations/language-models/open-ai#structured-outputs).
  - For older models (e.g. gpt-3.5-turbo, gpt-4):
    ```java
    OpenAiChatModel.builder()
        ...
        .responseFormat("json_object")
        .build();
    ```

- For Azure OpenAI:
```java
AzureOpenAiChatModel.builder()
    ...
    .responseFormat(new ChatCompletionsJsonResponseFormat())
    .build();
```

- For Vertex AI Gemini:
```java
VertexAiGeminiChatModel.builder()
    ...
    .responseMimeType("application/json")
    .build();
```

또는 Java 클래스에서 명시적 스키마를 지정하여:

```java
VertexAiGeminiChatModel.builder()
    ...
    .responseSchema(SchemaHelper.fromClass(Person.class))
    .build();
```

JSON 스키마로부터:

```java
VertexAiGeminiChatModel.builder()
    ...
    .responseSchema(Schema.builder()...build())
    .build();
```

- For Google AI Gemini:
```java
GoogleAiGeminiChatModel.builder()
    ...
    .responseFormat(ResponseFormat.JSON)
    .build();
```

또는 Java 클래스에서 명시적 스키마를 지정하여:

```java
GoogleAiGeminiChatModel.builder()
    ...
    .responseFormat(ResponseFormat.builder()
        .type(JSON)
        .jsonSchema(JsonSchemas.jsonSchemaFrom(Person.class).get())
        .build())
    .build();
```

JSON 스키마로부터:

```java
GoogleAiGeminiChatModel.builder()
    ...
    .responseFormat(ResponseFormat.builder()
        .type(JSON)
        .jsonSchema(JsonSchema.builder()...build())
        .build())
    .build();
```

- For Mistral AI:
```java
MistralAiChatModel.builder()
    ...
    .responseFormat(MistralAiResponseFormatType.JSON_OBJECT)
    .build();
```

- For Ollama:
```java
OllamaChatModel.builder()
    ...
    .responseFormat(JSON)
    .build();
```

- 다른 모델 제공자의 경우: 기본 모델 제공자가 JSON 모드를 지원하지 않는 경우,
프롬프트 엔지니어링이 최선의 방법입니다. 또한 더 많은 결정성을 위해 `temperature`를 낮춰보세요.

[더 많은 예제](https://github.com/langchain4j/langchain4j-examples/blob/main/other-examples/src/main/java/OtherServiceExamples.java)


## 스트리밍

AI 서비스는 `TokenStream` 반환 타입을 사용할 때 [응답을 스트리밍](/tutorials/response-streaming)으로 토큰 단위로 제공할 수 있습니다:
```java

interface Assistant {

    TokenStream chat(String message);
}

StreamingChatModel model = OpenAiStreamingChatModel.builder()
    .apiKey(System.getenv("OPENAI_API_KEY"))
    .modelName(GPT_4_O_MINI)
    .build();

Assistant assistant = AiServices.create(Assistant.class, model);

TokenStream tokenStream = assistant.chat("농담 하나 해주세요");

CompletableFuture<ChatResponse> futureResponse = new CompletableFuture<>();

tokenStream
    .onPartialResponse((String partialResponse) -> System.out.println(partialResponse))
    .onPartialThinking((PartialThinking partialThinking) -> System.out.println(partialThinking))
    .onRetrieved((List<Content> contents) -> System.out.println(contents))
    .onIntermediateResponse((ChatResponse intermediateResponse) -> System.out.println(intermediateResponse))
     // 도구가 실행되기 직전에 호출됩니다. BeforeToolExecution은 ToolExecutionRequest를 포함합니다 (예: 도구 이름, 도구 인수 등)
    .beforeToolExecution((BeforeToolExecution beforeToolExecution) -> System.out.println(beforeToolExecution))
     // 도구가 실행된 직후에 호출됩니다. ToolExecution은 ToolExecutionRequest와 도구 실행 결과를 포함합니다.
    .onToolExecuted((ToolExecution toolExecution) -> System.out.println(toolExecution))
    .onCompleteResponse((ChatResponse response) -> futureResponse.complete(response))
    .onError((Throwable error) -> futureResponse.completeExceptionally(error))
    .start();

futureResponse.join(); // 스트리밍 프로세스(다른 스레드에서 실행)가 완료될 때까지 메인 스레드를 차단합니다
```

### Flux
`TokenStream` 대신 `Flux<String>`을 사용할 수도 있습니다.
이를 위해 `langchain4j-reactor` 모듈을 임포트하세요:
```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-reactor</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```
```java
interface Assistant {

  Flux<String> chat(String message);
}
```

[스트리밍 예제](https://github.com/langchain4j/langchain4j-examples/blob/main/other-examples/src/main/java/ServiceWithStreamingExample.java)


## 채팅 메모리

AI 서비스는 이전 상호작용을 "기억"하기 위해 [채팅 메모리](/tutorials/chat-memory)를 사용할 수 있습니다:
```java
Assistant assistant = AiServices.builder(Assistant.class)
    .chatModel(model)
    .chatMemory(MessageWindowChatMemory.withMaxMessages(10))
    .build();
```
이 시나리오에서는 동일한 `ChatMemory` 인스턴스가 AI 서비스의 모든 호출에 사용됩니다.
그러나 이 접근 방식은 여러 사용자가 있는 경우 작동하지 않습니다.
각 사용자가 개별 대화를 유지하려면 자신만의 `ChatMemory` 인스턴스가 필요하기 때문입니다.

이 문제의 해결책은 `ChatMemoryProvider`를 사용하는 것입니다:
```java

interface Assistant  {
    String chat(@MemoryId int memoryId, @UserMessage String message);
}

Assistant assistant = AiServices.builder(Assistant.class)
    .chatModel(model)
    .chatMemoryProvider(memoryId -> MessageWindowChatMemory.withMaxMessages(10))
    .build();

String answerToKlaus = assistant.chat(1, "Hello, my name is Klaus");
String answerToFrancine = assistant.chat(2, "Hello, my name is Francine");
```
이 시나리오에서는 `ChatMemoryProvider`가 각 메모리 ID마다 하나씩 두 개의 서로 다른 `ChatMemory` 인스턴스를 제공합니다.

이런 방식으로 `ChatMemory`를 사용할 때는 메모리 누수를 방지하기 위해 더 이상 필요하지 않은 대화의 메모리를 제거하는 것도 중요합니다. AI 서비스에서 내부적으로 사용되는 채팅 메모리에 접근할 수 있도록 하려면 이를 정의하는 인터페이스가 `ChatMemoryAccess`를 확장하면 충분합니다.
```java

interface Assistant extends ChatMemoryAccess {
    String chat(@MemoryId int memoryId, @UserMessage String message);
}
```
이를 통해 단일 대화의 `ChatMemory` 인스턴스에 접근하고 대화가 종료되면 이를 제거할 수 있습니다.

```java
String answerToKlaus = assistant.chat(1, "Hello, my name is Klaus");
String answerToFrancine = assistant.chat(2, "Hello, my name is Francine");

List<ChatMessage> messagesWithKlaus = assistant.getChatMemory(1).messages();
boolean chatMemoryWithFrancineEvicted = assistant.evictChatMemory(2);
```

:::note
AI 서비스 메서드에 `@MemoryId`로 주석이 달린 매개변수가 없는 경우,
`ChatMemoryProvider`의 `memoryId` 값은 기본적으로 문자열 `"default"`가 됩니다.
:::

:::note
동일한 `@MemoryId`에 대해 AI 서비스를 동시에 호출해서는 안 됩니다.
이렇게 하면 `ChatMemory`가 손상될 수 있습니다.
현재 AI 서비스는 동일한 `@MemoryId`에 대한 동시 호출을 방지하는 메커니즘을 구현하지 않습니다.
:::

- [단일 ChatMemory 예제](https://github.com/langchain4j/langchain4j-examples/blob/main/other-examples/src/main/java/ServiceWithMemoryExample.java)
- [각 사용자별 ChatMemory 예제](https://github.com/langchain4j/langchain4j-examples/blob/main/other-examples/src/main/java/ServiceWithMemoryForEachUserExample.java)
- [단일 영구 ChatMemory 예제](https://github.com/langchain4j/langchain4j-examples/blob/main/other-examples/src/main/java/ServiceWithPersistentMemoryExample.java)
- [각 사용자별 영구 ChatMemory 예제](https://github.com/langchain4j/langchain4j-examples/blob/main/other-examples/src/main/java/ServiceWithPersistentMemoryForEachUserExample.java)


## 도구 (함수 호출)

AI 서비스는 LLM이 사용할 수 있는 도구로 구성할 수 있습니다:

```java

class Tools {

    @Tool
    int add(int a, int b) {
        return a + b;
    }

    @Tool
    int multiply(int a, int b) {
        return a * b;
    }
}

Assistant assistant = AiServices.builder(Assistant.class)
    .chatModel(model)
    .tools(new Tools())
    .build();

String answer = assistant.chat("1+2와 3*4는 무엇입니까?");
```
이 시나리오에서 LLM은 최종 답변을 제공하기 전에
`add(1, 2)`와 `multiply(3, 4)` 메서드를 실행하도록 요청합니다.
LangChain4j는 이러한 메서드를 자동으로 실행합니다.

도구에 대한 자세한 내용은 [여기](/tutorials/tools#high-level-tool-api)에서 찾을 수 있습니다.


## RAG

AI 서비스는 [기본 RAG](/tutorials/rag#naive-rag)를 활성화하기 위해 `ContentRetriever`로 구성할 수 있습니다:
```java

EmbeddingStore embeddingStore  = ...
EmbeddingModel embeddingModel = ...

ContentRetriever contentRetriever = new EmbeddingStoreContentRetriever(embeddingStore, embeddingModel);

Assistant assistant = AiServices.builder(Assistant.class)
    .chatModel(model)
    .contentRetriever(contentRetriever)
    .build();
```

`RetrievalAugmentor`를 구성하면 질문 변환, 재순위 매기기 등과 같은
[고급 RAG](/tutorials/rag#advanced-rag) 기능을 활성화할 수 있어 더 많은 유연성을 제공합니다:
```java
RetrievalAugmentor retrievalAugmentor = DefaultRetrievalAugmentor.builder()
        .queryTransformer(...)
        .queryRouter(...)
        .contentAggregator(...)
        .contentInjector(...)
        .executor(...)
        .build();

Assistant assistant = AiServices.builder(Assistant.class)
    .chatModel(model)
    .retrievalAugmentor(retrievalAugmentor)
    .build();
```

RAG에 대한 자세한 내용은 [여기](/tutorials/rag)에서 찾을 수 있습니다.

더 많은 RAG 예제는 [여기](https://github.com/langchain4j/langchain4j-examples/tree/main/rag-examples/src/main/java)에서 찾을 수 있습니다.


## 자동 모더레이션

AI 서비스는 자동으로 콘텐츠 모더레이션을 수행할 수 있습니다. 부적절한 콘텐츠가 감지되면 원본 `Moderation` 객체를 포함하는 `ModerationException`이 발생합니다.
이 객체에는 플래그가 지정된 특정 텍스트와 같은 플래그가 지정된 콘텐츠에 대한 정보가 포함됩니다.

자동 모더레이션은 AI 서비스를 구축할 때 구성할 수 있습니다:

```java
Assistant assistant = AiServices.builder(Assistant.class)
    .chatModel(model)
    .moderationModel(moderationModel)  // 모더레이션 모델 구성
    .build();
```


[예제](https://github.com/langchain4j/langchain4j-examples/blob/main/other-examples/src/main/java/ServiceWithAutoModerationExample.java)

## 프로그래밍 방식의 ChatRequest 재작성

일부 상황에서는 `ChatRequest`를 LLM에 보내기 전에 수정하는 것이 유용할 수 있습니다. 예를 들어, 사용자 메시지에 추가 컨텍스트를 추가하거나 외부 조건에 따라 시스템 메시지를 수정해야 할 수 있습니다.

`ChatRequest`에 적용할 변환을 구현하는 `UnaryOperator<ChatRequest>`로 AI 서비스를 구성하여 이를 수행할 수 있습니다:

```java
Assistant assistant = AiServices.builder(Assistant.class)
    .chatModel(model)
    .chatRequestTransformer(transformingFunction)  // ChatRequest에 적용할 변환 함수 구성
    .build();
```

필요한 `ChatRequest` 변환을 구현하기 위해 `ChatMemory`에도 접근해야 하는 경우, `chatRequestTransformer` 메서드를 `BiFunction<ChatRequest, Object, ChatRequest>`로 구성할 수도 있으며, 여기서 이 함수에 전달되는 두 번째 매개변수는 메모리 ID입니다.

## 여러 AI 서비스 체인하기
LLM 기반 애플리케이션의 로직이 복잡해질수록,
소프트웨어 개발에서 일반적인 관행처럼 더 작은 부분으로 나누는 것이 더욱 중요해집니다.

예를 들어, 모든 가능한 시나리오를 설명하기 위해 시스템 프롬프트에 많은 지침을 넣는 것은
오류와 비효율성을 초래하기 쉭습니다. 지침이 너무 많으면 LLM이 일부를 간과할 수 있습니다.
또한 지침이 제시되는 순서도 중요하기 때문에 프로세스가 더욱 어려워집니다.

이 원칙은 도구, RAG, 그리고 `temperature`, `maxTokens` 등과 같은 모델 매개변수에도 적용됩니다.

여러분의 챗봇은 항상 모든 도구를 인식할 필요가 없을 것입니다.
예를 들어, 사용자가 단순히 챗봇에게 인사하거나 작별 인사를 할 때,
LLM에게 수십 개 또는 수백 개의 도구에 대한 접근 권한을 주는 것은 비용이 많이 들고
(LLM 호출에 포함된 각 도구는 상당한 수의 토큰을 소비합니다)
때로는 위험하기까지 하며, 의도하지 않은 결과를 초래할 수 있습니다
(LLM은 환각을 일으키거나 의도하지 않은 입력으로 도구를 호출하도록 조작될 수 있습니다).

RAG에 관해서: 비슷하게, LLM에 일부 컨텍스트를 제공해야 할 때가 있지만,
추가 비용이 발생하고 (더 많은 컨텍스트 = 더 많은 토큰)
응답 시간이 증가하므로 (더 많은 컨텍스트 = 더 높은 대기 시간) 항상 그럴 필요는 없습니다.

모델 매개변수에 관해서: 특정 상황에서는 LLM이 매우 결정론적이어야 할 수 있으므로
낮은 `temperature`를 설정할 수 있습니다. 다른 경우에는 더 높은 `temperature`를 선택할 수 있습니다.

요점은, 더 작고 구체적인 컴포넌트가 개발, 테스트, 유지보수 및 이해하기에 더 쉽고 저렴하다는 것입니다.

고려해야 할 또 다른 측면은 두 가지 극단입니다:
- 애플리케이션이 흐름을 제어하고 LLM이 컴포넌트 중 하나일 뿐인
매우 결정론적인 애플리케이션을 선호하십니까?
- 아니면 LLM이 완전한 자율성을 가지고 애플리케이션을 주도하기를 원하십니까?

또는 상황에 따라 두 가지를 혼합한 것일까요?
애플리케이션을 더 작고 관리 가능한 부분으로 분해하면 이 모든 옵션이 가능합니다.

AI 서비스는 일반적인 (결정론적인) 소프트웨어 컴포넌트로 사용하고 결합할 수 있습니다:
- 하나의 AI 서비스를 다른 AI 서비스 다음에 호출할 수 있습니다 (체이닝).
- 결정론적 및 LLM 기반 `if`/`else` 문을 사용할 수 있습니다 (AI 서비스는 `boolean`을 반환할 수 있습니다).
- 결정론적 및 LLM 기반 `switch` 문을 사용할 수 있습니다 (AI 서비스는 `enum`을 반환할 수 있습니다).
- 결정론적 및 LLM 기반 `for`/`while` 루프를 사용할 수 있습니다 (AI 서비스는 `int` 및 기타 숫자 타입을 반환할 수 있습니다).
- 단위 테스트에서 AI 서비스를 모킹할 수 있습니다 (인터페이스이므로).
- 각 AI 서비스를 격리하여 통합 테스트할 수 있습니다.
- 각 AI 서비스에 대해 별도로 평가하고 최적의 매개변수를 찾을 수 있습니다.
- 등등

간단한 예를 들어보겠습니다.
제 회사를 위한 챗봇을 만들고 싶습니다.
사용자가 챗봇에게 인사하면,
LLM에 의존하지 않고 미리 정의된 인사말로 응답하기를 원합니다.
사용자가 질문을 하면, LLM이 회사의 내부 지식 기반을 사용하여 응답을 생성하기를 원합니다 (RAG).

이 작업을 2개의 별도 AI 서비스로 분해하는 방법은 다음과 같습니다:
```java
interface GreetingExpert {

    @UserMessage("다음 텍스트가 인사말입니까? 텍스트: {{it}}")
    boolean isGreeting(String text);
}

interface ChatBot {

    @SystemMessage("당신은 Miles of Smiles라는 회사의 예의 바른 챗봇입니다.")
    String reply(String userMessage);
}

class MilesOfSmiles {

    private final GreetingExpert greetingExpert;
    private final ChatBot chatBot;

    ...

    public String handle(String userMessage) {
        if (greetingExpert.isGreeting(userMessage)) {
            return "Miles of Smiles에서 인사드립니다! 어떻게 당신의 하루를 더 나아지게 할 수 있을까요?";
        } else {
            return chatBot.reply(userMessage);
        }
    }
}

GreetingExpert greetingExpert = AiServices.create(GreetingExpert.class, llama2);

ChatBot chatBot = AiServices.builder(ChatBot.class)
    .chatModel(gpt4)
    .contentRetriever(milesOfSmilesContentRetriever)
    .build();

MilesOfSmiles milesOfSmiles = new MilesOfSmiles(greetingExpert, chatBot);

String greeting = milesOfSmiles.handle("Hello");
System.out.println(greeting); // Miles of Smiles에서 인사드립니다! 어떻게 당신의 하루를 더 나아지게 할 수 있을까요?

String answer = milesOfSmiles.handle("어떤 서비스를 제공하나요?");
System.out.println(answer); // Miles of Smiles에서는 다양한 서비스를 제공합니다 ...
```

텍스트가 인사말인지 아닌지를 식별하는 간단한 작업에는 더 저렴한 Llama2를 사용하고,
더 복잡한 작업에는 콘텐츠 리트리버 (RAG)와 함께 더 비싼 GPT-4를 사용했음을 주목하세요.

이것은 매우 간단하고 다소 단순한 예제이지만, 아이디어를 보여주기를 바랍니다.

이제 `GreetingExpert`와 `ChatBot`을 모두 모킹하고 `MilesOfSmiles`를 격리하여 테스트할 수 있습니다.
또한 `GreetingExpert`와 `ChatBot`을 별도로 통합 테스트할 수 있습니다.
둘을 별도로 평가하고 각 하위 작업에 대한 최적의 매개변수를 찾거나,
장기적으로는 각 특정 하위 작업에 대해 작은 전문화된 모델을 파인튜닝할 수도 있습니다.


## 테스팅

- [고객 지원 에이전트의 통합 테스팅 예제](https://github.com/langchain4j/langchain4j-examples/blob/main/customer-support-agent-example/src/test/java/dev/langchain4j/example/CustomerSupportAgentIT.java)


## 관련 튜토리얼
- [LangChain4j AiServices 튜토리얼](https://www.sivalabs.in/langchain4j-ai-services-tutorial/) by [Siva](https://www.sivalabs.in/)

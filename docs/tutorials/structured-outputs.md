---
sidebar_position: 11
---

# 구조화된 출력

:::note
"구조화된 출력"이라는 용어는 과도하게 사용되며 두 가지를 가리킬 수 있습니다:
- LLM이 구조화된 형식으로 출력을 생성하는 일반적인 기능 (이 페이지에서 다루는 내용)
- OpenAI의 [구조화된 출력](https://platform.openai.com/docs/guides/structured-outputs) 기능,
응답 형식과 도구(함수 호출) 모두에 적용됩니다.
:::

많은 LLM과 LLM 제공업체가 구조화된 형식, 일반적으로 JSON으로 출력을 생성하는 것을 지원합니다.
이러한 출력은 쉽게 Java 객체로 매핑되어 애플리케이션의 다른 부분에서 사용할 수 있습니다.

예를 들어, `Person` 클래스가 있다고 가정해 봅시다:
```java
record Person(String name, int age, double height, boolean married) {
}
```
다음과 같은 구조화되지 않은 텍스트에서 `Person` 객체를 추출하고자 합니다:
```
John은 42세이며 독립적인 삶을 살고 있습니다.
그는 키가 1.75미터이며 자신감 있게 생활합니다.
현재 미혼이며, 개인적인 목표와 관심사에 집중할 수 있는 자유를 즐기고 있습니다.
```

현재 LLM과 LLM 제공업체에 따라 이를 달성할 수 있는 세 가지 방법이 있습니다
(가장 신뢰할 수 있는 것부터 가장 덜 신뢰할 수 있는 순서로):
- [JSON 스키마](/tutorials/structured-outputs#json-schema)
- [프롬프팅 + JSON 모드](/tutorials/structured-outputs#prompting--json-mode)
- [프롬프팅](/tutorials/structured-outputs#prompting)


## JSON 스키마
일부 LLM 제공업체(현재 Azure OpenAI, Google AI Gemini, Mistral, Ollama 및 OpenAI)는
원하는 출력을 위해 [JSON 스키마](https://json-schema.org/overview/what-is-jsonschema)를 지정할 수 있게 해줍니다.
지원되는 모든 LLM 제공업체를 [여기](/integrations/language-models) "JSON Schema" 열에서 확인할 수 있습니다.

요청에 JSON 스키마가 지정되면, LLM은 이 스키마를 준수하는 출력을 생성할 것으로 예상됩니다.

:::note
JSON 스키마는 LLM 제공업체 API 요청의 전용 속성에 지정되며
프롬프트(예: 시스템 또는 사용자 메시지)에 자유 형식 지침을 포함할 필요가 없음을 유의하세요.
:::

LangChain4j는 저수준 `ChatModel` API와
고수준 AI Service API 모두에서 JSON 스키마 기능을 지원합니다.

### `ChatModel`과 함께 JSON 스키마 사용

저수준 `ChatModel` API에서 JSON 스키마는
`ChatRequest`를 생성할 때 LLM 제공업체에 구애받지 않는 `ResponseFormat`과 `JsonSchema`를 사용하여 지정할 수 있습니다:
```java
ResponseFormat responseFormat = ResponseFormat.builder()
        .type(JSON) // 타입은 TEXT (기본값) 또는 JSON일 수 있습니다
        .jsonSchema(JsonSchema.builder()
                .name("Person") // OpenAI는 스키마 이름 지정을 요구합니다
                .rootElement(JsonObjectSchema.builder() // 아래 [1] 참조
                        .addStringProperty("name")
                        .addIntegerProperty("age")
                        .addNumberProperty("height")
                        .addBooleanProperty("married")
                        .required("name", "age", "height", "married") // 아래 [2] 참조
                        .build())
                .build())
        .build();

UserMessage userMessage = UserMessage.from("""
        John은 42세이며 독립적인 삶을 살고 있습니다.
        그는 키가 1.75미터이며 자신감 있게 생활합니다.
        현재 미혼이며, 개인적인 목표와 관심사에 집중할 수 있는 자유를 즐기고 있습니다.
        """);

ChatRequest chatRequest = ChatRequest.builder()
        .responseFormat(responseFormat)
        .messages(userMessage)
        .build();

ChatModel chatModel = OpenAiChatModel.builder()
        .apiKey(System.getenv("OPENAI_API_KEY"))
        .modelName("gpt-4o-mini")
        .logRequests(true)
        .logResponses(true)
        .build();
// 또는
ChatModel chatModel = AzureOpenAiChatModel.builder()
        .endpoint(System.getenv("AZURE_OPENAI_URL"))
        .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
        .deploymentName("gpt-4o-mini")
        .logRequestsAndResponses(true)
        .build();
// 또는
ChatModel chatModel = GoogleAiGeminiChatModel.builder()
        .apiKey(System.getenv("GOOGLE_AI_GEMINI_API_KEY"))
        .modelName("gemini-1.5-flash")
        .logRequestsAndResponses(true)
        .build();
// 또는
ChatModel chatModel = OllamaChatModel.builder()
        .baseUrl("http://localhost:11434")
        .modelName("llama3.1")
        .logRequests(true)
        .logResponses(true)
        .build();
// 또는
ChatModel chatModel = MistralAiChatModel.builder()
        .apiKey(System.getenv("MISTRAL_AI_API_KEY"))
        .modelName("mistral-small-latest")
        .logRequests(true)
        .logResponses(true)
        .build();

ChatResponse chatResponse = chatModel.chat(chatRequest);

String output = chatResponse.aiMessage().text();
System.out.println(output); // {"name":"John","age":42,"height":1.75,"married":false}

Person person = new ObjectMapper().readValue(output, Person.class);
System.out.println(person); // Person[name=John, age=42, height=1.75, married=false]
```
참고:
- [1] - 대부분의 경우, 루트 요소는 `JsonObjectSchema` 타입이어야 하지만:
  - Azure OpenAI, Mistral, Ollama, OpenAI 및 OpenAI Official도 루트 요소로 `JsonRawSchema`를 허용합니다
  - Gemini는 루트 요소로 `JsonEnumSchema`와 `JsonArraySchema`도 허용합니다
- [2] - 필수 프로퍼티는 명시적으로 지정되어야 합니다. 그렇지 않으면 선택적으로 간주됩니다.

JSON 스키마의 구조는 `JsonSchemaElement` 인터페이스를 사용하여 정의되며,
다음과 같은 하위 타입이 있습니다:
- `JsonObjectSchema` - 객체 타입용
- `JsonStringSchema` - `String`, `char`/`Character` 타입용
- `JsonIntegerSchema` - `int`/`Integer`, `long`/`Long`, `BigInteger` 타입용
- `JsonNumberSchema` - `float`/`Float`, `double`/`Double`, `BigDecimal` 타입용
- `JsonBooleanSchema` - `boolean`/`Boolean` 타입용
- `JsonEnumSchema` - `enum` 타입용
- `JsonArraySchema` - 배열과 컬렉션용 (예: `List`, `Set`)
- `JsonReferenceSchema` - 재귀 지원용 (예: `Person`이 `Set<Person> children` 필드를 가짐)
- `JsonAnyOfSchema` - 다형성 지원용 (예: `Shape`가 `Circle` 또는 `Rectangle`일 수 있음)
- `JsonNullSchema` - nullable 타입 지원용
- `JsonRawSchema` - 사용자 정의 완전 정의 JSON 스키마 사용용

#### `JsonObjectSchema`

`JsonObjectSchema`는 중첩된 프로퍼티를 가진 객체를 나타냅니다.
일반적으로 `JsonSchema`의 루트 요소입니다.

`JsonObjectSchema`에 프로퍼티를 추가하는 여러 가지 방법이 있습니다:
1. `properties(Map<String, JsonSchemaElement> properties)` 메서드를 사용하여 모든 프로퍼티를 한 번에 추가할 수 있습니다:
```java
JsonSchemaElement citySchema = JsonStringSchema.builder()
        .description("날씨 예보를 반환해야 하는 도시")
        .build();

JsonSchemaElement temperatureUnitSchema = JsonEnumSchema.builder()
        .enumValues("CELSIUS", "FAHRENHEIT")
        .build();

Map<String, JsonSchemaElement> properties = Map.of(
        "city", citySchema,
        "temperatureUnit", temperatureUnitSchema
);

JsonSchemaElement rootElement = JsonObjectSchema.builder()
        .addProperties(properties)
        .required("city") // 필수 프로퍼티는 명시적으로 지정해야 합니다
        .build();
```

2. `addProperty(String name, JsonSchemaElement jsonSchemaElement)` 메서드를 사용하여 개별적으로 프로퍼티를 추가할 수 있습니다:
```java
JsonSchemaElement rootElement = JsonObjectSchema.builder()
        .addProperty("city", citySchema)
        .addProperty("temperatureUnit", temperatureUnitSchema)
        .required("city")
        .build();
```

3. `add{Type}Property(String name)` 또는 `add{Type}Property(String name, String description)` 메서드 중 하나를 사용하여 개별적으로 프로퍼티를 추가할 수 있습니다:
```java
JsonSchemaElement rootElement = JsonObjectSchema.builder()
        .addStringProperty("city", "날씨 예보를 반환해야 하는 도시")
        .addEnumProperty("temperatureUnit", List.of("CELSIUS", "FAHRENHEIT"))
        .required("city")
        .build();
```

더 자세한 내용은
[JsonObjectSchema](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/model/chat/request/json/JsonObjectSchema.java)의
Javadoc을 참조하세요.

#### `JsonStringSchema`

`JsonStringSchema`를 생성하는 예:
```java
JsonSchemaElement stringSchema = JsonStringSchema.builder()
        .description("사람의 이름")
        .build();
```

#### `JsonIntegerSchema`

`JsonIntegerSchema`를 생성하는 예:
```java
JsonSchemaElement integerSchema = JsonIntegerSchema.builder()
        .description("사람의 나이")
        .build();
```

#### `JsonNumberSchema`

`JsonNumberSchema`를 생성하는 예:
```java
JsonSchemaElement numberSchema = JsonNumberSchema.builder()
        .description("사람의 키")
        .build();
```

#### `JsonBooleanSchema`

`JsonBooleanSchema`를 생성하는 예:
```java
JsonSchemaElement booleanSchema = JsonBooleanSchema.builder()
        .description("그 사람이 결혼했나요?")
        .build();
```

#### `JsonEnumSchema`

`JsonEnumSchema`를 생성하는 예:
```java
JsonSchemaElement enumSchema = JsonEnumSchema.builder()
        .description("사람의 결혼 상태")
        .enumValues(List.of("SINGLE", "MARRIED", "DIVORCED"))
        .build();
```

#### `JsonArraySchema`

문자열 배열을 정의하는 `JsonArraySchema`를 생성하는 예:
```java
JsonSchemaElement itemSchema = JsonStringSchema.builder()
        .description("사람의 이름")
        .build();

JsonSchemaElement arraySchema = JsonArraySchema.builder()
        .description("텍스트에서 찾은 모든 사람들의 이름")
        .items(itemSchema)
        .build();
```

#### `JsonReferenceSchema`

`JsonReferenceSchema`는 재귀를 지원하는 데 사용될 수 있습니다:
```java
String reference = "person"; // 참조는 스키마 내에서 고유해야 합니다

JsonObjectSchema jsonObjectSchema = JsonObjectSchema.builder()
        .addStringProperty("name")
        .addProperty("children", JsonArraySchema.builder()
                .items(JsonReferenceSchema.builder()
                        .reference(reference)
                        .build())
                .build())
        .required("name", "children")
        .definitions(Map.of(reference, JsonObjectSchema.builder()
                .addStringProperty("name")
                .addProperty("children", JsonArraySchema.builder()
                        .items(JsonReferenceSchema.builder()
                                .reference(reference)
                                .build())
                        .build())
                .required("name", "children")
                .build()))
        .build();
```

:::note
`JsonReferenceSchema`는 현재 Azure OpenAI, Mistral 및 OpenAI에서만 지원됩니다.
:::

#### `JsonAnyOfSchema`

`JsonAnyOfSchema`는 다형성을 지원하는 데 사용될 수 있습니다:
```java
JsonSchemaElement circleSchema = JsonObjectSchema.builder()
        .addNumberProperty("radius")
        .build();

JsonSchemaElement rectangleSchema = JsonObjectSchema.builder()
        .addNumberProperty("width")
        .addNumberProperty("height")
        .build();

JsonSchemaElement shapeSchema = JsonAnyOfSchema.builder()
        .anyOf(circleSchema, rectangleSchema)
        .build();

JsonSchema jsonSchema = JsonSchema.builder()
        .name("Shapes")
        .rootElement(JsonObjectSchema.builder()
                .addProperty("shapes", JsonArraySchema.builder()
                        .items(shapeSchema)
                        .build())
                .required(List.of("shapes"))
                .build())
        .build();

ResponseFormat responseFormat = ResponseFormat.builder()
        .type(ResponseFormatType.JSON)
        .jsonSchema(jsonSchema)
        .build();

UserMessage userMessage = UserMessage.from("""
        다음 텍스트에서 정보를 추출하세요:
        1. 반지름이 5인 원
        2. 너비가 10이고 높이가 20인 직사각형
        """);

ChatRequest chatRequest = ChatRequest.builder()
        .messages(userMessage)
        .responseFormat(responseFormat)
        .build();

ChatResponse chatResponse = model.chat(chatRequest);

System.out.println(chatResponse.aiMessage().text()); // {"shapes":[{"radius":5},{"width":10,"height":20}]}
```

:::note
`JsonAnyOfSchema`는 현재 OpenAI와 Azure OpenAI에서만 지원됩니다.
:::

#### `JsonRawSchema`

기존 스키마 문자열에서 `JsonRawSchema`를 생성하는 예:

```java
var rawSchema = """
{
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
        "city": {
            "type": "string"
        }
    },
    "required": ["city"],
    "additionalProperties": false
}
""";

JsonRawSchema schema = JsonRawSchema.from(rawSchema);
```

:::note
`JsonRawSchema`는 현재 Azure OpenAI, Mistral, Ollama, OpenAI 및 OpenAI Official에서만 지원됩니다.
:::


#### 설명 추가하기

`JsonReferenceSchema`를 제외한 모든 `JsonSchemaElement` 하위 타입은 `description` 프로퍼티를 가지고 있습니다.
LLM이 원하는 출력을 제공하지 않는 경우, 설명을 제공하여
LLM에 더 많은 지침과 올바른 출력 예시를 제공할 수 있습니다. 예를 들어:
```java
JsonSchemaElement stringSchema = JsonStringSchema.builder()
        .description("사람의 이름, 예: John Doe")
        .build();
```

#### 제한사항

`ChatModel`과 함께 JSON 스키마를 사용할 때 몇 가지 제한사항이 있습니다:
- 지원되는 Azure OpenAI, Google AI Gemini, Mistral, Ollama 및 OpenAI 모델에서만 작동합니다.
- OpenAI의 경우 아직 [스트리밍 모드](/tutorials/ai-services#streaming)에서 작동하지 않습니다.
Google AI Gemini, Mistral 및 Ollama의 경우, 모델을 생성/빌드할 때 `responseSchema(...)`를 통해 JSON 스키마를 지정할 수 있습니다.
- `JsonReferenceSchema`와 `JsonAnyOfSchema`는 현재 Azure OpenAI, Mistral 및 OpenAI에서만 지원됩니다.


### AI Services와 함께 JSON 스키마 사용

[AI Services](/tutorials/ai-services)를 사용할 때, 동일한 작업을 훨씬 쉽고 적은 코드로 달성할 수 있습니다:
```java
interface PersonExtractor {

    Person extractPersonFrom(String text);
}

ChatModel chatModel = OpenAiChatModel.builder() // 아래 [1] 참조
        .apiKey(System.getenv("OPENAI_API_KEY"))
        .modelName("gpt-4o-mini")
        .supportedCapabilities(RESPONSE_FORMAT_JSON_SCHEMA) // 아래 [2] 참조
        .strictJsonSchema(true) // 아래 [2] 참조
        .logRequests(true)
        .logResponses(true)
        .build();
// 또는
ChatModel chatModel = AzureOpenAiChatModel.builder() // 아래 [1] 참조
        .endpoint(System.getenv("AZURE_OPENAI_URL"))
        .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
        .deploymentName("gpt-4o-mini")
        .strictJsonSchema(true)
        .supportedCapabilities(RESPONSE_FORMAT_JSON_SCHEMA) // 아래 [3] 참조
        .logRequestsAndResponses(true)
        .build();
// 또는
ChatModel chatModel = GoogleAiGeminiChatModel.builder() // 아래 [1] 참조
        .apiKey(System.getenv("GOOGLE_AI_GEMINI_API_KEY"))
        .modelName("gemini-1.5-flash")
        .supportedCapabilities(RESPONSE_FORMAT_JSON_SCHEMA) // 아래 [4] 참조
        .logRequestsAndResponses(true)
        .build();
// 또는
ChatModel chatModel = OllamaChatModel.builder() // 아래 [1] 참조
        .baseUrl("http://localhost:11434")
        .modelName("llama3.1")
        .supportedCapabilities(RESPONSE_FORMAT_JSON_SCHEMA) // 아래 [5] 참조
        .logRequests(true)
        .logResponses(true)
        .build();
// 또는
ChatModel chatModel = MistralAiChatModel.builder()
         .apiKey(System.getenv("MISTRAL_AI_API_KEY"))
         .modelName("mistral-small-latest")
         .supportedCapabilities(RESPONSE_FORMAT_JSON_SCHEMA) // 아래 [6] 참조
         .logRequests(true)
         .logResponses(true)
         .build();

PersonExtractor personExtractor = AiServices.create(PersonExtractor.class, chatModel); // 아래 [1] 참조

String text = """
        John은 42세이며 독립적인 삶을 살고 있습니다.
        그는 키가 1.75미터이며 자신감 있게 생활합니다.
        현재 미혼이며, 개인적인 목표와 관심사에 집중할 수 있는 자유를 즐기고 있습니다.
        """;

Person person = personExtractor.extractPersonFrom(text);

System.out.println(person); // Person[name=John, age=42, height=1.75, married=false]
```
참고:
- [1] - Quarkus 또는 Spring Boot 애플리케이션에서는 `ChatModel`과 AI Service를 명시적으로 생성할 필요가 없습니다.
이러한 빈들은 자동으로 생성됩니다. 자세한 정보:
[Quarkus용](https://docs.quarkiverse.io/quarkus-langchain4j/dev/ai-services.html),
[Spring Boot용](https://docs.langchain4j.dev/tutorials/spring-boot-integration#spring-boot-starter-for-declarative-ai-services).
- [2] - OpenAI에 대한 JSON 스키마 기능을 활성화하려면 필수입니다. [여기](/integrations/language-models/open-ai#structured-outputs-for-response-format)에서 자세한 내용을 확인하세요.
- [3] - [Azure OpenAI](/integrations/language-models/azure-open-ai)에 대한 JSON 스키마 기능을 활성화하려면 필수입니다.
- [4] - [Google AI Gemini](/integrations/language-models/google-ai-gemini)에 대한 JSON 스키마 기능을 활성화하려면 필수입니다.
- [5] - [Ollama](/integrations/language-models/ollama)에 대한 JSON 스키마 기능을 활성화하려면 필수입니다.
- [6] - [Mistral](/integrations/language-models/mistral-ai)에 대한 JSON 스키마 기능을 활성화하려면 필수입니다.

다음 조건이 모두 충족될 때:
- AI Service 메서드가 POJO를 반환함
- 사용 중인 `ChatModel`이 JSON 스키마 기능을 [지원함](https://docs.langchain4j.dev/integrations/language-models/)
- 사용 중인 `ChatModel`에서 JSON 스키마 기능이 활성화됨

`ResponseFormat`과 `JsonSchema`가 지정된 반환 타입에 기반하여 자동으로 생성됩니다.

:::note
`ChatModel`을 구성할 때 JSON 스키마 기능을 명시적으로 활성화해야 합니다.
기본적으로 비활성화되어 있습니다.
:::

생성된 `JsonSchema`의 `name`은 반환 타입의 단순 이름(`getClass().getSimpleName()`)이며,
이 경우: "Person"입니다.

LLM이 응답하면 출력이 객체로 파싱되어 AI Service 메서드에서 반환됩니다.

지원되는 사용 사례의 많은 예시를
[여기](https://github.com/langchain4j/langchain4j/blob/main/langchain4j/src/test/java/dev/langchain4j/service/AiServicesWithJsonSchemaIT.java)와
[여기](https://github.com/langchain4j/langchain4j/blob/main/langchain4j/src/test/java/dev/langchain4j/service/AiServicesWithJsonSchemaWithDescriptionsIT.java)에서 찾을 수 있습니다.

#### 필수와 선택

기본적으로 생성된 `JsonSchema`의 모든 필드와 하위 필드는 **_선택적_**으로 간주됩니다.
이는 LLM이 충분한 정보가 없을 때 합성 데이터로 필드를 채우고 환각을 일으키는 경향이 있기 때문입니다
(예: 이름이 없을 때 "John Doe" 사용).

:::note
원시 타입(예: `int`, `boolean` 등)을 가진 선택적 필드는
LLM이 값을 제공하지 않으면 기본값으로 초기화됩니다
(예: `int`는 `0`, `boolean`은 `false` 등).
:::

:::note
선택적 `enum` 필드는 엄격 모드가 켜져 있을 때(`strictJsonSchema(true)`)도
여전히 환각된 값으로 채워질 수 있습니다.
:::

필드를 필수로 만들려면 `@JsonProperty(required = true)`로 주석을 추가할 수 있습니다:
```java
record Person(@JsonProperty(required = true) String name, String surname) {
}

interface PersonExtractor {

    Person extractPersonFrom(String text);
}
```

:::note
[도구](/tutorials/tools)와 함께 사용할 때는
모든 필드와 하위 필드가 기본적으로 **_필수_**로 간주됩니다.
:::

#### 설명 추가하기

LLM이 원하는 출력을 제공하지 않는 경우, 클래스와 필드에 `@Description`을 추가하여
LLM에 더 많은 지침과 올바른 출력 예시를 제공할 수 있습니다. 예를 들어:
```java
@Description("사람")
record Person(@Description("사람의 성과 이름, 예: John Doe") String name,
              @Description("사람의 나이, 예: 42") int age,
              @Description("사람의 키(미터), 예: 1.78") double height,
              @Description("결혼 여부, 예: false") boolean married) {
}
```

:::note
`enum` 값에 배치된 `@Description`은 **_효과가 없으며_** 생성된 JSON 스키마에
**_포함되지 않습니다_**:
```java
enum Priority {

    @Description("결제 게이트웨이 오류나 보안 침해와 같은 중요한 문제.") // 이것은 무시됩니다
    CRITICAL,

    @Description("주요 기능 오작동이나 광범위한 중단과 같은 높은 우선순위 문제.") // 이것은 무시됩니다
    HIGH,

    @Description("사소한 버그나 외관 문제와 같은 낮은 우선순위 문제.") // 이것은 무시됩니다
    LOW
}
```
:::

#### 제한사항

AI Services와 함께 JSON 스키마를 사용할 때 몇 가지 제한사항이 있습니다:
- 지원되는 Azure OpenAI, Google AI Gemini, Mistral, Ollama, OpenAI 모델에서만 작동합니다.
- `ChatModel`을 구성할 때 JSON 스키마 지원을 명시적으로 활성화해야 합니다.
- [스트리밍 모드](/tutorials/ai-services#streaming)에서는 작동하지 않습니다.
- 모든 타입이 지원되는 것은 아닙니다. 지원되는 타입 목록은 [여기](/tutorials/structured-outputs#supported-types)에서 확인하세요.
- POJO는 다음을 포함할 수 있습니다:
  - 스칼라/단순 타입 (예: `String`, `int`/`Integer`, `double`/`Double`, `boolean`/`Boolean` 등)
  - `enum`
  - 중첩된 POJO
  - `List<T>`, `Set<T>`, `T[]` (여기서 `T`는 스칼라, `enum` 또는 POJO)
- 재귀는 현재 Azure OpenAI, Mistral, OpenAI에서만 지원됩니다.
- 다형성은 아직 지원되지 않습니다. 반환되는 POJO와 중첩된 POJO는 구체 클래스여야 합니다.
인터페이스나 추상 클래스는 지원되지 않습니다.
- LLM이 JSON 스키마 기능을 지원하지 않거나, 활성화되지 않았거나, 타입이 지원되지 않는 경우
  AI Service는 [프롬프팅](/tutorials/structured-outputs#prompting)으로 폴백합니다.


## 프롬프팅 + JSON 모드

추가 정보가 곧 공개될 예정입니다.
그 동안 [이 섹션](/tutorials/ai-services#json-mode)과
[이 글](https://glaforge.dev/posts/2024/11/18/data-extraction-the-many-ways-to-get-llms-to-spit-json-content/)을 참조해 주세요.


## 프롬프팅

프롬프팅을 사용할 때 (JSON 스키마 지원이 활성화되지 않은 경우 기본 선택사항),
AI Service는 자동으로 형식 지침을 생성하고 LLM이 응답해야 할 형식을 나타내는
`UserMessage`의 끝에 추가합니다.
메서드가 반환되기 전에 AI Service는 LLM의 출력을 원하는 타입으로 파싱합니다.

[로깅을 활성화](/tutorials/logging)하여 추가된 지침을 확인할 수 있습니다.

:::note
이 방법은 다소 신뢰성이 떨어집니다.
LLM과 LLM 제공업체가 위에서 설명한 방법을 지원한다면, 그것들을 사용하는 것이 더 좋습니다.
:::


## 지원되는 타입

| 타입                          | JSON 스키마 | 프롬프팅 |
|-------------------------------|-------------|-----------|
| `POJO`                        | ✅           | ✅         |
| `List<POJO>`, `Set<POJO>`     | ✅           | ❌         |
| `Enum`                        | ✅           | ✅         |
| `List<Enum>`, `Set<Enum>`     | ✅           | ✅         |
| `List<String>`, `Set<String>` | ✅           | ✅         |
| `boolean`, `Boolean`          | ✅           | ✅         |
| `int`, `Integer`              | ✅           | ✅         |
| `long`, `Long`                | ✅           | ✅         |
| `float`, `Float`              | ✅           | ✅         |
| `double`, `Double`            | ✅           | ✅         |
| `byte`, `Byte`                | ❌           | ✅         |
| `short`, `Short`              | ❌           | ✅         |
| `BigInteger`                  | ❌           | ✅         |
| `BigDecimal`                  | ❌           | ✅         |
| `Date`                        | ❌           | ✅         |
| `LocalDate`                   | ❌           | ✅         |
| `LocalTime`                   | ❌           | ✅         |
| `LocalDateTime`               | ❌           | ✅         |
| `Map<?, ?>`                   | ❌           | ✅         |

몇 가지 예시:
```java
record Person(String firstName, String lastName) {}

enum Sentiment {
    POSITIVE, NEGATIVE, NEUTRAL
}

interface Assistant {

    Person extractPersonFrom(String text);

    Set<Person> extractPeopleFrom(String text);

    Sentiment extractSentimentFrom(String text);

    List<Sentiment> extractSentimentsFrom(String text);

    List<String> generateOutline(String topic);

    boolean isSentimentPositive(String text);

    Integer extractNumberOfPeopleMentionedIn(String text);
}
```

## 관련 튜토리얼
- [데이터 추출: LLM에게 JSON 콘텐츠를 출력하게 하는 여러 가지 방법](https://glaforge.dev/posts/2024/11/18/data-extraction-the-many-ways-to-get-llms-to-spit-json-content/) by [Guillaume Laforge](https://glaforge.dev/about/)
---
sidebar_position: 7
---

# 도구 (함수 호출)

일부 LLM은 텍스트 생성 외에도 작업을 트리거할 수 있습니다.

:::note
도구를 지원하는 모든 LLM은 [여기](/integrations/language-models)에서 찾을 수 있습니다 ("Tools" 열 참조).
:::

:::note
모든 LLM이 도구를 동일하게 잘 지원하는 것은 아닙니다.
도구를 이해하고, 선택하고, 올바르게 사용하는 능력은 특정 모델과 그 기능에 크게 의존합니다.
일부 모델은 도구를 전혀 지원하지 않을 수 있으며, 다른 모델은 신중한 프롬프트 엔지니어링이나
추가 시스템 지시사항이 필요할 수 있습니다.
:::

"도구" 또는 "함수 호출"로 알려진 개념이 있습니다.
이를 통해 LLM은 필요한 경우 개발자가 보통 정의한 하나 이상의 사용 가능한 도구를 호출할 수 있습니다.
도구는 웹 검색, 외부 API 호출 또는 특정 코드 조각 실행 등 무엇이든 될 수 있습니다.
LLM은 실제로 도구를 직접 호출할 수 없습니다. 대신 응답에서
(일반 텍스트로 응답하는 대신) 특정 도구를 호출하려는 의도를 표현합니다.
개발자로서 우리는 제공된 인자로 이 도구를 실행하고
도구 실행 결과를 다시 보고해야 합니다.

예를 들어, LLM 자체는 수학을 잘하지 못한다는 것을 알고 있습니다.
사용 사례에 가끔 수학 계산이 포함된다면 LLM에 "수학 도구"를 제공하고 싶을 수 있습니다.
LLM에 대한 요청에서 하나 또는 여러 도구를 선언하면,
적절하다고 판단되면 그 중 하나를 호출하기로 결정할 수 있습니다.
수학 문제와 수학 도구 집합이 주어지면, LLM은 질문에 올바르게 답하기 위해
먼저 제공된 수학 도구 중 하나를 호출해야 한다고 결정할 수 있습니다.

실제로 이것이 어떻게 작동하는지 봅시다 (도구 있음과 없음):

도구 없는 메시지 교환의 예:
```
요청:
- messages:
    - UserMessage:
        - text: 475695037565의 제곱근은 무엇입니까?

응답:
- AiMessage:
    - text: 475695037565의 제곱근은 약 689710입니다.
```
근접하지만 정확하지 않습니다.

다음 도구를 사용한 메시지 교환의 예:
```java
@Tool("주어진 2개의 숫자를 더합니다")
double sum(double a, double b) {
    return a + b;
}

@Tool("주어진 숫자의 제곱근을 반환합니다")
double squareRoot(double x) {
    return Math.sqrt(x);
}
```

```
요청 1:
- messages:
    - UserMessage:
        - text: 475695037565의 제곱근은 무엇입니까?
- tools:
    - sum(double a, double b): 주어진 2개의 숫자를 더합니다
    - squareRoot(double x): 주어진 숫자의 제곱근을 반환합니다

응답 1:
- AiMessage:
    - toolExecutionRequests:
        - squareRoot(475695037565)


... 여기서 "475695037565" 인자로 squareRoot 메서드를 실행하고 "689706.486532"라는 결과를 얻습니다 ...


요청 2:
- messages:
    - UserMessage:
        - text: 475695037565의 제곱근은 무엇입니까?
    - AiMessage:
        - toolExecutionRequests:
            - squareRoot(475695037565)
    - ToolExecutionResultMessage:
        - text: 689706.486532

응답 2:
- AiMessage:
    - text: 475695037565의 제곱근은 689706.486532입니다.
```

보시다시피 LLM이 도구에 접근할 수 있을 때, 적절한 경우 그 중 하나를 호출하기로 결정할 수 있습니다.

이것은 매우 강력한 기능입니다.
이 간단한 예에서는 LLM에 기본적인 수학 도구를 제공했지만,
예를 들어 `googleSearch`와 `sendEmail` 도구를 제공하고
"내 친구가 AI 분야의 최근 뉴스를 알고 싶어합니다. 간단한 요약을 friend@email.com으로 보내주세요"와 같은 쿼리를 한다면,
`googleSearch` 도구를 사용하여 최근 뉴스를 찾은 다음,
요약하고 `sendEmail` 도구를 사용하여 이메일로 요약을 보낼 수 있습니다.

:::note
LLM이 올바른 인자로 올바른 도구를 호출할 가능성을 높이려면,
명확하고 모호하지 않은 다음을 제공해야 합니다:
- 도구의 이름
- 도구가 하는 일과 언제 사용해야 하는지에 대한 설명
- 모든 도구 매개변수에 대한 설명

좋은 경험 법칙: 인간이 도구의 목적과 사용 방법을 이해할 수 있다면,
LLM도 그럴 가능성이 높습니다.
:::

LLM은 도구를 언제 호출하고 어떻게 호출할지 감지하도록 특별히 미세 조정되어 있습니다.
일부 모델은 한 번에 여러 도구를 호출할 수도 있습니다. 예를 들어,
[OpenAI](https://platform.openai.com/docs/guides/function-calling/parallel-function-calling).

:::note
모든 모델이 도구를 지원하는 것은 아닙니다.
어떤 모델이 도구를 지원하는지 보려면 [이](https://docs.langchain4j.dev/integrations/language-models/) 페이지의 "Tools" 열을 참조하세요.
:::

:::note
도구/함수 호출은 [JSON 모드](/tutorials/ai-services#json-mode)와 동일하지 않습니다.
:::

# 2가지 수준의 추상화

LangChain4j는 도구 사용을 위한 두 가지 수준의 추상화를 제공합니다:
- 저수준: `ChatModel`과 `ToolSpecification` API 사용
- 고수준: [AI 서비스](/tutorials/ai-services)와 `@Tool` 어노테이션이 달린 Java 메서드 사용

## 저수준 도구 API

저수준에서는 `ChatModel`의 `chat(ChatRequest)` 메서드를
사용할 수 있습니다. 비슷한 메서드가 `StreamingChatModel`에도 있습니다.

`ChatRequest`를 생성할 때 하나 이상의 `ToolSpecification`을 지정할 수 있습니다.

`ToolSpecification`은 도구에 대한 모든 정보를 포함하는 객체입니다:
- 도구의 `name`(이름)
- 도구의 `description`(설명)
- 도구의 `parameters`(매개변수)와 그 설명

도구에 대한 가능한 한 많은 정보를 제공하는 것이 권장됩니다:
명확한 이름, 포괄적인 설명, 각 매개변수에 대한 설명 등.

### 도구 사양 생성

`ToolSpecification`을 생성하는 두 가지 방법이 있습니다:

1. 수동으로
```java
ToolSpecification toolSpecification = ToolSpecification.builder()
    .name("getWeather")
    .description("주어진 도시의 날씨 예보를 반환합니다")
    .parameters(JsonObjectSchema.builder()
        .addStringProperty("city", "날씨 예보를 반환할 도시")
        .addEnumProperty("temperatureUnit", List.of("CELSIUS", "FAHRENHEIT"))
        .required("city") // 필수 속성은 명시적으로 지정해야 합니다
        .build())
    .build();
```

`JsonObjectSchema`에 대한 자세한 정보는 [여기](/tutorials/structured-outputs#jsonobjectschema)에서 찾을 수 있습니다.

2. 헬퍼 메서드 사용:
- `ToolSpecifications.toolSpecificationsFrom(Class)`
- `ToolSpecifications.toolSpecificationsFrom(Object)`
- `ToolSpecifications.toolSpecificationFrom(Method)`

```java
class WeatherTools {

    @Tool("주어진 도시의 날씨 예보를 반환합니다")
    String getWeather(
            @P("날씨 예보를 반환할 도시") String city,
            TemperatureUnit temperatureUnit
    ) {
        ...
    }
}

List<ToolSpecification> toolSpecifications = ToolSpecifications.toolSpecificationsFrom(WeatherTools.class);
```

### `ChatModel` 사용

`List<ToolSpecification>`이 있으면 모델을 호출할 수 있습니다:
```java
ChatRequest request = ChatRequest.builder()
    .messages(UserMessage.from("내일 런던의 날씨는 어떨까요?"))
    .toolSpecifications(toolSpecifications)
    .build();
ChatResponse response = model.chat(request);
AiMessage aiMessage = response.aiMessage();
```

LLM이 도구를 호출하기로 결정하면, 반환된 `AiMessage`는
`toolExecutionRequests` 필드에 데이터를 포함합니다.
이 경우 `AiMessage.hasToolExecutionRequests()`는 `true`를 반환합니다.
LLM에 따라 하나 또는 여러 개의 `ToolExecutionRequest` 객체를 포함할 수 있습니다
(일부 LLM은 여러 도구를 병렬로 호출하는 것을 지원합니다).

각 `ToolExecutionRequest`는 다음을 포함해야 합니다:
- 도구 호출의 `id`. 일부 LLM 제공자(예: Google, Ollama)는 이 ID를 생략할 수 있습니다.
- 호출할 도구의 `name`, 예: `getWeather`
- `arguments`(인자), 예: `{ "city": "London", "temperatureUnit": "CELSIUS" }`

`ToolExecutionRequest`들의 정보를 사용하여 도구를 수동으로 실행해야 합니다.

도구 실행 결과를 LLM에 다시 보내려면,
`ToolExecutionResultMessage`를 생성하고(각 `ToolExecutionRequest`마다 하나씩)
모든 이전 메시지와 함께 보내야 합니다:
```java

String result = "내일 런던에는 비가 올 것으로 예상됩니다.";
ToolExecutionResultMessage toolExecutionResultMessage = ToolExecutionResultMessage.from(toolExecutionRequest, result);
ChatRequest request2 = ChatRequest.builder()
        .messages(List.of(userMessage, aiMessage, toolExecutionResultMessage))
        .toolSpecifications(toolSpecifications)
        .build();
ChatResponse response2 = model.chat(request2);
```

### `StreamingChatModel` 사용

`List<ToolSpecification>`이 있으면 모델을 호출할 수 있습니다:
```java
ChatRequest request = ChatRequest.builder()
    .messages(UserMessage.from("내일 런던의 날씨는 어떨까요?"))
    .toolSpecifications(toolSpecifications)
    .build();

model.chat(request, new StreamingChatResponseHandler() {

    @Override
    public void onPartialResponse(String partialResponse) {
        System.out.println("onPartialResponse: " + partialResponse);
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

LLM이 도구를 호출하기로 결정하면, `onPartialToolCall(PartialToolCall)` 콜백이
일반적으로 여러 번 호출된 후 결국 `onCompleteToolCall(CompleteToolCall)` 콜백이
호출되어 해당 도구 호출의 스트리밍이 완료되었음을 나타냅니다.

:::note
모든 LLM 제공자가 부분 도구 호출을 스트리밍하는 것은 아닙니다.
일부 제공자(예: Bedrock, Google, Mistral, Ollama)는 완전한 도구 호출만 반환합니다.
이러한 경우 `onPartialToolCall` 콜백은 호출되지 않고 `onCompleteToolCall`만 호출됩니다.
:::

단일 도구 호출의 스트리밍이 어떤 모습일지에 대한 예입니다:
```
onPartialToolCall(index = 0, id = "call_abc", name = "get_weather", partialArguments = "{\"")
onPartialToolCall(index = 0, id = "call_abc", name = "get_weather", partialArguments = "city")
onPartialToolCall(index = 0, id = "call_abc", name = "get_weather", partialArguments = ""\":\"")
onPartialToolCall(index = 0, id = "call_abc", name = "get_weather", partialArguments = "London")
onPartialToolCall(index = 0, id = "call_abc", name = "get_weather", partialArguments = "\"}")
onCompleteToolCall(index = 0, id = "call_abc", name = "get_weather", arguments = "{\"city\":\"London\"}")
```

LLM이 여러 도구 호출을 시작하면 `index`가 증가하여 다른 `PartialToolCall`들을
서로 및 최종 `CompleteToolCall`과 연결할 수 있게 합니다.

전체 응답 스트리밍이 끝나고 `onCompleteResponse(ChatResponse)`가 호출되면,
`ChatResponse` 내부의 `AiMessage`는 스트리밍 중에 발생한 모든 도구 호출을 포함합니다.

## 고수준 도구 API
고수준 추상화에서는 Java 메서드에 `@Tool` 어노테이션을 달고
[AI 서비스](/tutorials/ai-services#tools-function-calling)를 생성할 때 지정할 수 있습니다.

AI 서비스는 이러한 메서드를 자동으로 `ToolSpecification`으로 변환하고
LLM과의 각 상호작용 요청에 포함시킵니다.
LLM이 도구를 호출하기로 결정하면, AI 서비스가 자동으로 적절한 메서드를 실행하고,
메서드의 반환 값(있는 경우)이 LLM에 다시 전송됩니다.
구현 세부사항은 `DefaultToolExecutor`에서 찾을 수 있습니다.

몇 가지 도구 예제:
```java
@Tool("쿼리에 대해 관련 URL을 Google에서 검색합니다")
public List<String> searchGoogle(@P("검색 쿼리") String query) {
    return googleSearchService.search(query);
}

@Tool("URL이 주어지면 웹 페이지의 내용을 반환합니다")
public String getWebPageContent(@P("페이지의 URL") String url) {
    Document jsoupDocument = Jsoup.connect(url).get();
    return jsoupDocument.body().text();
}
```

### 도구 메서드 제한사항
`@Tool`로 어노테이션된 메서드는:
- 정적(static) 또는 비정적(non-static)일 수 있습니다
- 모든 가시성(public, private 등)을 가질 수 있습니다.

### 도구 메서드 매개변수
`@Tool`로 어노테이션된 메서드는 다양한 타입의 매개변수를 여러 개 받을 수 있습니다:
- 기본 타입: `int`, `double` 등
- 객체 타입: `String`, `Integer`, `Double` 등
- 사용자 정의 POJO (중첩된 POJO 포함 가능)
- `enum`
- `List<T>`/`Set<T>` (여기서 `T`는 위에 언급된 타입 중 하나)
- `Map<K,V>` (`@P`를 사용하여 매개변수 설명에 `K`와 `V`의 타입을 수동으로 지정해야 함)

매개변수가 없는 메서드도 지원됩니다.

#### 필수 및 선택적 매개변수

기본적으로 모든 도구 메서드 매개변수는 **_필수_**로 간주됩니다.
이는 LLM이 이러한 매개변수에 대한 값을 생성해야 한다는 의미입니다.
매개변수를 선택적으로 만들려면 `@P(required = false)`로 어노테이션을 달면 됩니다:
```java
@Tool
void getTemperature(String location, @P(value = "온도 단위", required = false) Unit unit) {
    ...
}
```

복잡한 매개변수의 필드와 하위 필드도 기본적으로 **_필수_**로 간주됩니다.
필드를 선택적으로 만들려면 `@JsonProperty(required = false)`로 어노테이션을 달면 됩니다:
```java
record User(String name, @JsonProperty(required = false) String email) {}

@Tool
void add(User user) {
    ...
}
```

:::note
[구조화된 출력](/tutorials/structured-outputs)과 함께 사용될 때는
모든 필드와 하위 필드가 기본적으로 **_선택적_**으로 간주됩니다.
:::

재귀적 매개변수(예: `Set<Person> children` 필드를 가진 `Person` 클래스)는
현재 OpenAI에서만 지원됩니다.

### 도구 메서드 반환 타입
`@Tool`로 어노테이션된 메서드는 `void`를 포함하여 모든 타입을 반환할 수 있습니다.
메서드가 `void` 반환 타입을 가지면, 메서드가 성공적으로 반환되면 "Success" 문자열이 LLM에 전송됩니다.

메서드가 `String` 반환 타입을 가지면, 반환된 값이 변환 없이 그대로 LLM에 전송됩니다.

다른 반환 타입의 경우, 반환된 값이 LLM에 전송되기 전에 JSON 문자열로 변환됩니다.

### 다른 AI 서비스의 도구로 사용되는 AI 서비스

AI 서비스는 다른 AI 서비스의 도구로도 사용될 수 있습니다. 이는 많은 에이전트 사용 사례에서 유용하며, 하나의 AI 서비스가 특정 작업을 수행하기 위해 더 전문화된 다른 AI 서비스의 도움을 요청할 수 있습니다. 예를 들어, 다음과 같은 AI 서비스를 정의했다면:

```java
    interface RouterAgent {

        @dev.langchain4j.service.UserMessage("""
            다음 사용자 요청을 분석하고 'legal', 'medical' 또는 'technical'로 분류한 다음,
            도구로 제공된 해당 전문가에게 요청을 그대로 전달하세요.
            마지막으로 전문가로부터 받은 답변을 수정 없이 그대로 반환하세요.

            사용자 요청: '{{it}}'.
            """)
        String askToExpert(String request);
    }

    interface MedicalExpert {

        @dev.langchain4j.service.UserMessage("""
            당신은 의료 전문가입니다.
            다음 사용자 요청을 의학적 관점에서 분석하고 최상의 답변을 제공하세요.
            사용자 요청: {{it}}.
            """)
        @Tool("의료 전문가")
        String medicalRequest(String request);
    }

    interface LegalExpert {

        @dev.langchain4j.service.UserMessage("""
            당신은 법률 전문가입니다.
            다음 사용자 요청을 법적 관점에서 분석하고 최상의 답변을 제공하세요.
            사용자 요청: {{it}}.
            """)
        @Tool("법률 전문가")
        String legalRequest(String request);
    }

    interface TechnicalExpert {

        @dev.langchain4j.service.UserMessage("""
            당신은 기술 전문가입니다.
            다음 사용자 요청을 기술적 관점에서 분석하고 최상의 답변을 제공하세요.
            사용자 요청: {{it}}.
            """)
        @Tool("기술 전문가")
        String technicalRequest(String request);
    }
```

`RouterAgent`는 특정 분야의 전문가인 다른 3개의 AI 서비스를 도구로 사용하도록 구성하여 사용자 요청을 그들 중 하나로 라우팅할 수 있습니다.

```java
MedicalExpert medicalExpert = AiServices.builder(MedicalExpert.class)
        .chatModel(model)
        .build();
LegalExpert legalExpert = AiServices.builder(LegalExpert.class)
        .chatModel(model)
        .build();
TechnicalExpert technicalExpert = AiServices.builder(TechnicalExpert.class)
        .chatModel(model)
        .build();

RouterAgent routerAgent = AiServices.builder(RouterAgent.class)
        .chatModel(model)
        .tools(medicalExpert, legalExpert, technicalExpert)
        .build();

routerAgent.askToExpert("다리가 부러졌어요 어떻게 해야 하나요");
```

:::note
AI 서비스를 다른 AI 서비스의 도구로 사용하는 것은 복잡한 에이전트 시스템을 구축할 수 있게 하는 강력한 기능입니다. 그러나 이 접근법에는 알아야 할 몇 가지 중요한 단점도 있습니다:
- 이 구현은 LLM이 사용자 요청을 수정 없이 도구 호출로 복사-붙여넣기 해야 하며, 이는 오류가 발생하기 쉬운 작업일 수 있습니다.
- 다른 LLM을 도구로 호출하는 LLM은 다른 도구 호출과 마찬가지로 응답을 재처리해야 하며, 이는 시간과 소비된 토큰 측면에서 낭비적인 계산일 수 있습니다.
- 에이전트-도구는 완전히 분리된 AI 서비스이므로 호출하는 에이전트의 대화 메모리에 접근할 수 없어 더 많은 정보를 바탕으로 한 답변을 제공할 수 없습니다.
:::


### `@Tool`
`@Tool`로 어노테이션되고 AI 서비스 빌드 시 _명시적으로_ 지정된
모든 Java 메서드는 LLM에 의해 실행될 수 있습니다:
```java
interface MathGenius {

    String ask(String question);
}

class Calculator {

    @Tool
    double add(int a, int b) {
        return a + b;
    }

    @Tool
    double squareRoot(double x) {
        return Math.sqrt(x);
    }
}

MathGenius mathGenius = AiServices.builder(MathGenius.class)
    .chatModel(model)
    .tools(new Calculator())
    .build();

String answer = mathGenius.ask("475695037565의 제곱근은 무엇입니까?");

System.out.println(answer); // 475695037565의 제곱근은 689706.486532입니다.
```

`ask` 메서드가 호출되면, 이전 섹션에서 설명한 대로 LLM과 2번의 상호작용이 발생합니다.
그 상호작용 사이에 `squareRoot` 메서드가 자동으로 호출됩니다.

`@Tool` 어노테이션은 2개의 선택적 필드를 가집니다:
- `name`: 도구의 이름. 제공되지 않으면 메서드의 이름이 도구의 이름으로 사용됩니다.
- `value`: 도구의 설명.

도구에 따라 LLM은 설명 없이도 잘 이해할 수 있지만
(예를 들어, `add(a, b)`는 명백합니다),
일반적으로 명확하고 의미 있는 이름과 설명을 제공하는 것이 더 좋습니다.
이렇게 하면 LLM이 주어진 도구를 호출할지 여부와 호출 방법을 결정하는 데 더 많은 정보를 가질 수 있습니다.

### `@P`
메서드 매개변수는 선택적으로 `@P`로 어노테이션될 수 있습니다.

`@P` 어노테이션은 2개의 필드를 가집니다:
- `value`: 매개변수의 설명. 필수 필드.
- `required`: 매개변수가 필수인지 여부, 기본값은 `true`. 선택적 필드.

### `@Description`
클래스와 필드의 설명은 `@Description` 어노테이션을 사용하여 지정할 수 있습니다:

```java
@Description("실행할 쿼리")
class Query {

  @Description("선택할 필드")
  private List<String> select;

  @Description("필터링할 조건")
  private List<Condition> where;
}

@Tool
Result executeQuery(Query query) {
  ...
}
```

:::note
`enum` 값에 배치된 `@Description`은 **_효과가 없으며_** 생성된 JSON 스키마에 **_포함되지 않습니다_**:
```java
enum Priority {

    @Description("결제 게이트웨이 오류나 보안 침해와 같은 중요한 문제") // 무시됩니다
    CRITICAL,

    @Description("주요 기능 오작동이나 광범위한 중단과 같은 높은 우선순위 문제") // 무시됩니다
    HIGH,

    @Description("사소한 버그나 외관상 문제와 같은 낮은 우선순위 문제") // 무시됩니다
    LOW
}
```
:::

### `InvocationParameters`
AI 서비스를 호출할 때 도구에 추가 데이터를 전달하려면
`InvocationParameters`를 사용할 수 있습니다:
```java

interface Assistant {
    String chat(@UserMessage String userMessage, InvocationParameters parameters);
}

class Tools {
    @Tool
    String getWeather(String city, InvocationParameters parameters) {
        String userId = parameters.get("userId");
        UserPreferences preferences = getUserPreferences(userId);
        return weatherService.getWeather(city, preferences.temperatureUnits());
    }
}

InvocationParameters parameters = InvocationParameters.from(Map.of("userId", "12345"));
String response = assistant.chat("런던의 날씨는 어떻습니까?", parameters);
```

이 경우, LLM은 이러한 매개변수를 인식하지 못합니다.
이들은 LangChain4j와 사용자 코드에만 표시됩니다.

`InvocationParameters`는 다른 AI 서비스 구성요소 내에서도 접근할 수 있습니다:
- [`ToolProvider`](/tutorials/tools#specifying-tools-dynamically): `ToolProviderRequest` 내부에서
- [`ToolArgumentsErrorHandler`](/tutorials/tools#handling-tool-arguments-errors)
및 [`ToolExecutionErrorHandler`](https://docs.langchain4j.dev/tutorials/tools#handling-tool-execution-errors):
`ToolErrorContext` 내부에서
- [RAG 구성요소](/tutorials/rag/): `Query` -> `Metadata` 내부에서

매개변수는 가변적이고 스레드 안전한 `Map`에 저장됩니다.

AI 서비스의 단일 호출 동안 `InvocationParameters` 내에서 AI 서비스 구성요소 간에
데이터를 전달할 수 있습니다(예: 한 도구에서 다른 도구로 또는 RAG 구성요소에서 도구로).

### `@ToolMemoryId`
AI 서비스 메서드에 `@MemoryId`로 어노테이션된 매개변수가 있는 경우,
`@Tool` 메서드의 매개변수에도 `@ToolMemoryId`로 어노테이션을 달 수 있습니다:

```java
interface Assistant{
    String chat(@UserMessage String userMessage, @MemoryId memoryId);
}

class Tools {
    @Tool
    String addCalendarEvent(CalendarEvent event, @ToolMemoryId memoryId) {
        ...
    }
}

String answer = assistant.chat("내일 14시에 클라우스와 미팅이 있습니다", "12345");
```

AI 서비스 메서드에 제공된 값이 자동으로 `@Tool` 메서드에 전달됩니다.
이 기능은 여러 사용자 및/또는 사용자당 여러 대화/메모리가 있고
`@Tool` 메서드 내에서 이들을 구별하려는 경우 유용합니다.

### 도구 동시 실행

기본적으로 LLM이 한 번에 **_여러_** 도구를 호출할 때(병렬 도구 호출이라고도 함),
AI 서비스는 이들을 순차적으로 실행합니다. 도구를 동시에 실행하려면,
AI 서비스를 빌드할 때 `executeToolsConcurrently()` 또는 `executeToolsConcurrently(Executor)`를 호출할 수 있습니다.
이러한 옵션 중 하나를 활성화하면 도구가 동시에 실행됩니다(한 가지 예외 있음 - 아래 참조).
기본 또는 지정된 `Executor`를 사용합니다.

#### `ChatModel` 사용 시:
- LLM이 여러 도구를 호출하면, `Executor`를 사용하여 별도의 스레드에서 동시에 실행됩니다.
- LLM이 단일 도구를 호출하면, 리소스 낭비를 피하기 위해 동일한(호출자) 스레드에서 실행되며,
`Executor`는 **_사용되지 않습니다_**.

#### `StreamingChatModel` 사용 시:
- LLM이 여러 도구를 호출하면, `Executor`를 사용하여 별도의 스레드에서 동시에 실행됩니다.
각 도구는 `StreamingChatResponseHandler.onCompleteToolCall(CompleteToolCall)`이
호출되는 즉시 실행되며, 다른 도구나 응답 스트리밍 완료를 기다리지 않습니다.
- LLM이 단일 도구를 호출하면, `Executor`를 사용하여 별도의 스레드에서 실행됩니다.
그 시점에서는 LLM이 얼마나 많은 도구를 호출할지 아직 알 수 없기 때문에
동일한 스레드에서 실행할 수 없습니다.

### 실행된 도구에 접근하기
AI 서비스 호출 중에 실행된 도구에 접근하려면,
반환 타입을 `Result` 클래스로 래핑하면 쉽게 할 수 있습니다:
```java
interface Assistant {

    Result<String> chat(String userMessage);
}

Result<String> result = assistant.chat("예약 123-456을 취소해주세요");

String answer = result.content();
List<ToolExecution> toolExecutions = result.toolExecutions();

ToolExecution toolExecution = toolExecutions.get(0);
ToolExecutionRequest request = toolExecution.request();
String result = toolExecution.result(); // 텍스트로 된 도구 실행 결과
Object resultObject = toolExecution.resultObject(); // 도구가 반환한 실제 값
```

스트리밍 모드에서는 `onToolExecuted` 콜백을 지정하여 수행할 수 있습니다:
```java
interface Assistant {

    TokenStream chat(String message);
}

TokenStream tokenStream = assistant.chat("예약을 취소해주세요");

tokenStream
    .onToolExecuted((ToolExecution toolExecution) -> System.out.println(toolExecution))
    .onPartialResponse(...)
    .onCompleteResponse(...)
    .onError(...)
    .start();
```

### 프로그래매틱하게 도구 지정하기

AI 서비스를 사용할 때 도구를 프로그래매틱하게 지정할 수도 있습니다.
이 접근법은 도구를 데이터베이스나 구성 파일과 같은
외부 소스에서 로드할 수 있어 많은 유연성을 제공합니다.

도구 이름, 설명, 매개변수 이름 및 설명은
모두 `ToolSpecification`을 사용하여 구성할 수 있습니다:
```java
ToolSpecification toolSpecification = ToolSpecification.builder()
        .name("get_booking_details")
        .description("예약 세부정보를 반환합니다")
        .parameters(JsonObjectSchema.builder()
                .properties(Map.of(
                        "bookingNumber", JsonStringSchema.builder()
                                .description("B-12345 형식의 예약 번호")
                                .build()
                ))
                .build())
        .build();
```

각 `ToolSpecification`에 대해 LLM이 생성한 도구 실행 요청을 처리할
`ToolExecutor` 구현을 제공해야 합니다:
```java
ToolExecutor toolExecutor = (toolExecutionRequest, memoryId) -> {
    Map<String, Object> arguments = fromJson(toolExecutionRequest.arguments());
    String bookingNumber = arguments.get("bookingNumber").toString();
    Booking booking = getBooking(bookingNumber);
    return booking.toString();
};
```

하나 또는 여러 개의 (`ToolSpecification`, `ToolExecutor`) 쌍이 있으면,
AI 서비스를 생성할 때 이를 지정할 수 있습니다:
```java
Assistant assistant = AiServices.builder(Assistant.class)
    .chatModel(chatModel)
    .tools(Map.of(toolSpecification, toolExecutor))
    .build();
```

### 동적으로 도구 지정하기

AI 서비스를 사용할 때, 각 호출마다 도구를 동적으로 지정할 수도 있습니다.
AI 서비스가 호출될 때마다 호출되고 현재 LLM 요청에 포함되어야 할 도구를
제공하는 `ToolProvider`를 구성할 수 있습니다.
`ToolProvider`는 `ToolProviderRequest`를 받아들이고
(`UserMessage`, 채팅 메모리 ID 및 [`InvocationParameters`](/tutorials/tools#invocationparameters)를 포함)
`ToolSpecification`에서 `ToolExecutor`로의 `Map` 형태의 도구를 포함하는 `ToolProviderResult`를 반환합니다.

사용자의 메시지에 "booking"이라는 단어가 포함된 경우에만 `get_booking_details` 도구를 추가하는 방법의 예입니다:
```java
ToolProvider toolProvider = (toolProviderRequest) -> {
    if (toolProviderRequest.userMessage().singleText().contains("booking")) {
        ToolSpecification toolSpecification = ToolSpecification.builder()
            .name("get_booking_details")
            .description("예약 세부정보를 반환합니다")
            .parameters(JsonObjectSchema.builder()
                .addStringProperty("bookingNumber")
                .build())
            .build();
        return ToolProviderResult.builder()
            .add(toolSpecification, toolExecutor)
            .build();
    } else {
        return null;
    }
};

Assistant assistant = AiServices.builder(Assistant.class)
    .chatModel(model)
    .toolProvider(toolProvider)
    .build();
```

AI 서비스가 동일한 호출에서 프로그래매틱하게 지정된 도구와 동적으로 지정된 도구를 모두 사용할 수 있습니다.

### 도구 실행 요청 결과를 즉시 반환하기

기본적으로 도구 실행 요청의 결과는 LLM에 다시 전송되어 이 결과를 사용하고 추가로 재처리합니다. 그러나 일부 상황에서는 도구 실행 요청이 생성한 결과가 이미 AI 서비스 호출의 예상 결과를 나타냅니다. 이 경우 도구가 즉시/직접 결과를 반환하도록 구성하여 LLM의 낭비적이고 리소스를 소비하는 재처리를 건너뛸 수 있습니다. 이는 다음 예제와 같이 `@Tool` 어노테이션의 `returnBehavior` 필드를 구성하여 수행할 수 있습니다:

```java
class CalculatorWithImmediateReturn {

    @Tool(returnBehavior = ReturnBehavior.IMMEDIATE)
    double add(int a, int b) {
        return a + b;
    }
}
```

:::note
이 기능은 `Result<T>` 반환 타입을 가진 AI 서비스에서만 지원됩니다. 다른 반환 타입을 가진 AI 서비스에서 사용하려고 하면 `IllegalConfigurationException`이 발생합니다. `Result<T>`에 대한 자세한 정보는 [반환 타입](/tutorials/ai-services#return-types)을 참조하세요.
:::

이런 방식으로 다음과 같은 `Assistant` 서비스가

```java
interface Assistant {
    Result<String> chat(String userMessage);
}
```

위의 `CalculatorWithImmediateReturn` 도구를 사용하도록 구성되면

```java
Assistant assistant = AiServices.builder(Assistant.class)
        .chatModel(model)
        .tools(new CalculatorWithImmediateReturn())
        .build();
```

도구 호출에서 직접 응답을 반환합니다. 예를 들어, 어시스턴트에게

```java
Result<String> result = assistant.chat("37 더하기 87은 얼마입니까?");
```

이렇게 하면 null 콘텐츠를 가진 `Result`가 생성되고, 실제 `124`의 응답은 `result.toolExecutions()`에서 검색해야 합니다. 즉시 반환이 없으면, LLM은 `add` 도구 실행 요청의 결과를 재처리해야 하므로 `37과 87을 더한 결과는 124입니다.`와 같은 응답을 반환합니다.

또한 LLM이 여러 도구를 호출하고 그 중 하나라도 즉시 반환이 아닌 경우 재처리가 발생한다는 점에 주의하세요.

### 오류 처리

#### 도구 이름 오류 처리

LLM이 도구 호출에 대해 환각을 일으킬 수 있습니다.
즉, 존재하지 않는 이름의 도구를 사용하려고 요청할 수 있습니다.
이 경우 기본적으로 LangChain4j는 문제를 보고하는 예외를 발생시키지만,
이러한 상황에서 사용할 전략을 AI 서비스에 제공하여
다른 동작을 구성할 수 있습니다.

이 전략은 사용할 수 없는 도구를 호출하려는 요청이 포함된 `ToolExecutionRequest`에 대한 결과로 어떤 `ToolExecutionResultMessage`를 생성해야 하는지 정의하는 `Function<ToolExecutionRequest, ToolExecutionResultMessage>`의 구현입니다. 예를 들어, 이전에 요청한 도구가 존재하지 않음을 알고 다른 도구 호출을 재시도하도록 유도하는 응답을 LLM에 반환하는 전략으로 AI 서비스를 구성할 수 있습니다. 다음 예제와 같습니다:

```java
AssistantHallucinatedTool assistant = AiServices.builder(AssistantHallucinatedTool.class)
        .chatModel(chatModel)
        .tools(new HelloWorld())
        .hallucinatedToolNameStrategy(toolExecutionRequest -> ToolExecutionResultMessage.from(
                toolExecutionRequest, "Error: there is no tool called " + toolExecutionRequest.name()))
        .build();
```

#### 도구 인자 오류 처리

기본적으로 도구 인자에 문제가 있을 때(예: LLM이 유효하지 않은 JSON을 생성),
AI 서비스는 도구를 실행할 수 없으므로 예외와 함께 실패합니다.

AI 서비스에 `ToolArgumentsErrorHandler`를 구성하여 이 동작을 사용자 정의할 수 있습니다:

```java
Assistant assistant = AiServices.builder(Assistant.class)
        .chatModel(chatModel)
        .tools(tools)
        .toolArgumentsErrorHandler((error, errorContext) -> ...)
        .build();
```

현재 `ToolArgumentsErrorHandler` 내에서 오류를 처리하는 두 가지 방법이 있습니다:

- 예외 발생: AI 서비스 흐름이 중단됩니다.
- 텍스트 메시지 반환(예: 오류 설명): LLM에 다시 전송되어
  적절하게 응답할 수 있습니다(예를 들어 오류를 수정하고 재시도).

첫 번째 접근법의 예입니다:

```java
Assistant assistant = AiServices.builder(Assistant.class)
        .chatModel(chatModel)
        .tools(tools)
        .toolArgumentsErrorHandler((error, errorContext) -> { throw MyCustomException(error); })
        .build();

try {
    assistant.chat(...);
} catch (MyCustomException e) {
    // handle e
}
```

두 번째 접근법의 예입니다:

```java
Assistant assistant = AiServices.builder(Assistant.class)
        .chatModel(chatModel)
        .tools(tools)
        .toolArgumentsErrorHandler((error, errorContext) -> ToolErrorHandlerResult.text("Something is wrong with tool arguments: " + error.getMessage()))
        .build();
```

#### 도구 실행 오류 처리

기본적으로 `@Tool`로 어노테이션된 메서드가 `Exception`을 발생시키면,
`Exception`의 메시지(`e.getMessage()`)가 도구 실행 결과로 LLM에 전송됩니다.
이를 통해 LLM은 필요하다고 판단되면 실수를 수정하고 재시도할 수 있습니다.

AI 서비스에 `ToolExecutionErrorHandler`를 구성하여 이 동작을 사용자 정의할 수 있습니다:

```java
Assistant assistant = AiServices.builder(Assistant.class)
        .chatModel(chatModel)
        .tools(tools)
        .toolExecutionErrorHandler((error, errorContext) -> ToolErrorHandlerResult.text("Something is wrong with tool execution: " + error.getMessage()))
        .build();
```

`ToolArgumentsErrorHandler`와 마찬가지로 `ToolExecutionErrorHandler`에서 오류를 처리하는 두 가지 방법이 있습니다:
예외를 발생시키거나 텍스트 메시지를 반환합니다.

## 모델 컨텍스트 프로토콜 (MCP)

[MCP 서버에서 도구를 가져올](https://modelcontextprotocol.io/docs/concepts/tools) 수도 있습니다.
이에 대한 자세한 정보는 [여기](/tutorials/mcp/#creating-an-mcp-tool-provider)에서 찾을 수 있습니다.

## 관련 튜토리얼

- [도구에 대한 훌륭한 가이드](https://www.youtube.com/watch?v=cjI_6Siry-s)
  [Tales from the jar side (Ken Kousen)](https://www.youtube.com/@talesfromthejarside) 제작

## 예제

- [도구 예제](https://github.com/langchain4j/langchain4j-examples/blob/main/other-examples/src/main/java/ServiceWithToolsExample.java)
- [동적 도구 예제](https://github.com/langchain4j/langchain4j-examples/blob/main/other-examples/src/main/java/ServiceWithDynamicToolsExample.java)

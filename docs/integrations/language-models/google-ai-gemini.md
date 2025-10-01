---
sidebar_position: 7
---

# Google AI Gemini

https://ai.google.dev/gemini-api/docs

## Maven 의존성

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-google-ai-gemini</artifactId>
    <version>1.6.0</version>
</dependency>
```

## API 키

여기에서 무료로 API 키를 받을 수 있습니다: https://ai.google.dev/gemini-api/docs/api-key .

## 사용 가능한 모델

문서에서 [사용 가능한 모델](https://ai.google.dev/gemini-api/docs/models/gemini) 목록을 확인하세요.

* `gemini-2.0-flash`
* `gemini-1.5-flash`
* `gemini-1.5-pro`
* `gemini-1.0-pro`

## GoogleAiGeminiChatModel

일반적인 `chat(...)` 메서드를 사용할 수 있습니다:

```java
ChatModel gemini = GoogleAiGeminiChatModel.builder()
    .apiKey(System.getenv("GEMINI_AI_KEY"))
    .modelName("gemini-1.5-flash")
    ...
    .build();

String response = gemini.chat("안녕하세요 Gemini!");
```

또한 `ChatResponse chat(ChatRequest req)` 메서드도 사용 가능합니다:

```java
ChatModel gemini = GoogleAiGeminiChatModel.builder()
    .apiKey(System.getenv("GEMINI_AI_KEY"))
    .modelName("gemini-1.5-flash")
    .build();

ChatResponse chatResponse = gemini.chat(ChatRequest.builder()
    .messages(UserMessage.from(
        "'strawberry'라는 단어에 R이 몇 개 있나요?"))
    .build());

String response = chatResponse.aiMessage().text();
```

### 구성

```java
ChatModel gemini = GoogleAiGeminiChatModel.builder()
    .httpClientBuilder(...)
    .defaultRequestParameters(...)
    .apiKey(System.getenv("GEMINI_AI_KEY"))
    .baseUrl(...)
    .modelName("gemini-1.5-flash")
    .maxRetries(...)
    .temperature(1.0)
    .topP(0.95)
    .topK(64)
    .seed(42)
    .frequencyPenalty(...)
    .presencePenalty(...)
    .maxOutputTokens(8192)
    .timeout(Duration.ofSeconds(60))
    .responseFormat(ResponseFormat.JSON) // or .responseFormat(ResponseFormat.builder()...build()) 
    .stopSequences(List.of(...))
    .toolConfig(GeminiFunctionCallingConfig.builder()...build()) // or below
    .toolConfig(GeminiMode.ANY, List.of("fnOne", "fnTwo"))
    .allowCodeExecution(true)
    .includeCodeExecution(true)
    .logRequestsAndResponses(true)
    .safetySettings(List<GeminiSafetySetting> or Map<GeminiHarmCategory, GeminiHarmBlockThreshold>)
    .thinkingConfig(...)
    .returnThinking(true)
    .sendThinking(true)
    .responseLogprobs(...)
    .logprobs(...)
    .enableEnhancedCivicAnswers(...)
    .listeners(...)
    .supportedCapabilities(...)
    .build();
```

## GoogleAiGeminiStreamingChatModel
`GoogleAiGeminiStreamingChatModel`은 응답 텍스트를 토큰 단위로 스트리밍할 수 있게 해줍니다.
응답은 `StreamingChatResponseHandler`로 처리해야 합니다. 
```java
StreamingChatModel gemini = GoogleAiGeminiStreamingChatModel.builder()
        .apiKey(System.getenv("GEMINI_AI_KEY"))
        .modelName("gemini-1.5-flash")
        .build();

CompletableFuture<ChatResponse> futureResponse = new CompletableFuture<>();

gemini.chat("Java에 대한 농담을 들려주세요", new StreamingChatResponseHandler() {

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

## 도구

도구(함수 호출이라고도 함)가 지원되며, 병렬 호출도 포함됩니다.
Gemini가 함수 호출을 요청할 수 있도록 하나 이상의 `ToolSpecification`으로 구성된 `ChatRequest`를 받는
`chat(ChatRequest)` 메서드를 사용할 수 있습니다.
또는 LangChain4j의 `AiServices`를 사용하여 정의할 수 있습니다.

다음은 `AiServices`를 사용한 날씨 도구의 예시입니다:

```java
record WeatherForecast(
    String location,
    String forecast,
    int temperature) {}

class WeatherForecastService {
    @Tool("위치의 날씨 예보 가져오기")
    WeatherForecast getForecast(
        @P("예보를 가져올 위치") String location) {
        if (location.equals("Paris")) {
            return new WeatherForecast("Paris", "맑음", 20);
        } else if (location.equals("London")) {
            return new WeatherForecast("London", "비", 15);
        } else if (location.equals("Tokyo")) {
            return new WeatherForecast("Tokyo", "따뜻함", 32);
        } else {
            return new WeatherForecast("알려지지 않음", "알 수 없음", 0);
        }
    }
}

interface WeatherAssistant {
    String chat(String userMessage);
}

WeatherForecastService weatherForecastService =
    new WeatherForecastService();

ChatModel gemini = GoogleAiGeminiChatModel.builder()
    .apiKey(System.getenv("GEMINI_AI_KEY"))
    .modelName("gemini-1.5-flash")
    .temperature(0.0)
    .build();

WeatherAssistant weatherAssistant =
    AiServices.builder(WeatherAssistant.class)
        .chatModel(gemini)
        .tools(weatherForecastService)
        .build();

String tokyoWeather = weatherAssistant.chat(
        "도쿄의 날씨 예보는 어떤가요?");

System.out.println("Gemini> " + tokyoWeather);
// Gemini> 도쿄의 날씨 예보는 온도가 32도로
//         따뜻합니다.
```

## 구조화된 출력

구조화된 출력에 대한 자세한 정보는 [여기](/tutorials/structured-outputs)를 참조하세요.

### 자유 형식 텍스트에서 타입 안전 데이터 추출
Large Language Models는 비구조화된 텍스트에서 구조화된 정보를 추출하는 데 뛰어납니다.
다음 예제에서는 `AiServices`를 사용하여 날씨 예보 텍스트에서 타입 안전한 `WeatherForecast` 객체를 검색합니다:
```java
// 날씨 예보를 나타내는
// 타입 안전 / 강타입 객체

record WeatherForecast(
    @Description("최저 온도")
    Integer minTemperature,
    @Description("최고 온도")
    Integer maxTemperature,
    @Description("비 올 확률")
    boolean rain
) { }

// Gemini와 상호작용하기 위한 인터페이스 계약

interface WeatherForecastAssistant {
    WeatherForecast extract(String forecast);
}

// 데이터를 추출해봅시다:

ChatModel gemini = GoogleAiGeminiChatModel.builder()
    .apiKey(System.getenv("GEMINI_AI_KEY"))
    .modelName("gemini-1.5-flash")
    .supportedCapabilities(RESPONSE_FORMAT_JSON_SCHEMA) // 구조화된 출력 기능을 활성화하려면 이것이 필요합니다
    .build();

WeatherForecastAssistant forecastAssistant =
    AiServices.builder(WeatherForecastAssistant.class)
        .chatModel(gemini)
        .build();

WeatherForecast forecast = forecastAssistant.extract("""
    Morning: The day dawns bright and clear in Osaka, with crisp
    autumn air and sunny skies. Expect temperatures to hover
    around 18°C (64°F) as you head out for your morning stroll
    through Namba.
    Afternoon: The sun continues to shine as the city buzzes with
    activity. Temperatures climb to a comfortable 22°C (72°F).
    Enjoy a leisurely lunch at one of Osaka's many outdoor cafes,
    or take a boat ride on the Okawa River to soak in the beautiful
    scenery.
    Evening: As the day fades, expect clear skies and a slight chill
    in the air. Temperatures drop to 15°C (59°F). A cozy dinner at a
    traditional Izakaya will be the perfect way to end your day in
    Osaka.
    Overall: A beautiful autumn day in Osaka awaits, perfect for
    exploring the city's vibrant streets, enjoying the local cuisine,
    and soaking in the sights.
    Don't forget: Pack a light jacket for the evening and wear
    comfortable shoes for all the walking you'll be doing.
    """);
```

### 응답 형식 / 응답 스키마
`GoogleAiGeminiChatModel`을 생성할 때나 호출할 때 `ResponseFormat`을 지정할 수 있습니다.
`GoogleAiGeminiChatModel`을 생성할 때 레시피에 대한 JSON 스키마를 정의하는 예제를 살펴봅시다:
```java
ResponseFormat responseFormat = ResponseFormat.builder()
        .type(ResponseFormatType.JSON)
        .jsonSchema(JsonSchema.builder() // 아래 [1] 참조
                .rootElement(JsonObjectSchema.builder()
                        .addStringProperty("title")
                        .addIntegerProperty("preparationTimeMinutes")
                        .addProperty("ingredients", JsonArraySchema.builder()
                                .items(new JsonStringSchema())
                                .build())
                        .addProperty("steps", JsonArraySchema.builder()
                                .items(new JsonStringSchema())
                                .build())
                        .build())
                .build())
        .build();

ChatModel gemini = GoogleAiGeminiChatModel.builder()
        .apiKey(System.getenv("GEMINI_AI_KEY"))
        .modelName("gemini-1.5-flash")
        .responseFormat(responseFormat)
        .build();

String recipeResponse = gemini.chat("딸기를 사용한 디저트 레시피를 제안해주세요");

System.out.println(recipeResponse);
```
참고:
- [1] - `JsonSchema`는 `JsonSchemas.jsonSchemaFrom()` 헬퍼 메서드를 사용하여 클래스에서 자동으로 생성할 수 있습니다.
```java
JsonSchema jsonSchema = JsonSchemas.jsonSchemaFrom(TripItinerary.class).get();
```

`GoogleAiGeminiChatModel`을 호출할 때 레시피에 대한 JSON 스키마를 정의하는 예제를 살펴봅시다:
```java
ChatModel gemini = GoogleAiGeminiChatModel.builder()
        .apiKey(System.getenv("GEMINI_AI_KEY"))
        .modelName("gemini-1.5-flash")
        .build();

ResponseFormat responseFormat = ...;

ChatRequest chatRequest = ChatRequest.builder()
        .messages(UserMessage.from("딸기를 사용한 디저트 레시피를 제안해주세요"))
        .responseFormat(responseFormat)
        .build();

ChatResponse chatResponse = gemini.chat(chatRequest);

System.out.println(chatResponse.aiMessage().text());
```

### JSON 모드

Gemini가 JSON으로 응답하도록 강제할 수 있습니다:

```java
ChatModel gemini = GoogleAiGeminiChatModel.builder()
    .apiKey(System.getenv("GEMINI_AI_KEY"))
    .modelName("gemini-1.5-flash")
    .responseFormat(ResponseFormat.JSON)
    .build();

String roll = gemini.chat("6면체 주사위를 굴려주세요");

System.out.println(roll);
// {"주사위": "3"}
```

시스템 프롬프트로 JSON 출력이 어떻게 보여야 하는지 더 자세히 설명할 수 있습니다.
Gemini는 일반적으로 제안된 스키마를 따르지만, 보장되지는 않습니다.
JSON 스키마의 확실한 적용을 원한다면, 이전 섹션에서 설명한 대로 응답 형식을 정의해야 합니다.


## Python 코드 실행

함수 호출을 넘어서, Google AI Gemini는 샌드박스 환경에서 Python 코드를 생성하고 실행할 수 있습니다.
이는 더 고급 계산이나 논리가 필요한 상황에 특히 흥미롭습니다.

```java
ChatModel gemini = GoogleAiGeminiChatModel.builder()
    .apiKey(System.getenv("GEMINI_AI_KEY"))
    .modelName("gemini-1.5-flash")
    .allowCodeExecution(true)
    .includeCodeExecutionOutput(true)
    .build();
```

2가지 빌더 메서드가 있습니다:
* `allowCodeExecution(true)`: Gemini가 Python 코딩을 할 수 있도록 함
* `includeCodeExecutionOutput(true)`: 생성된 실제 Python 스크립트와 실행 결과를 보고 싶을 때

```java
ChatResponse mathQuizz = gemini.chat(
    SystemMessage.from("""
        당신은 전문 수학자입니다.
        수학 문제나 논리 문제를 받으면,
        Python 프로그램을 만들어 해결하고,
        실행하여 결과를 반환할 수 있습니다.
        """),
    UserMessage.from("""
        피보나치와 아커만 함수를 구현하세요.
        `fibonacci(22)` - ackermann(3, 4)의 결과는 무엇인가요?
        """)
);
```

Gemini는 Python 스크립트를 작성하고, 서버에서 실행한 후 결과를 반환합니다.
코드와 실행 출력을 보고 싶다고 요청했으므로, 답변은 다음과 같을 것입니다:

~~~
Code executed:
```python
def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

def ackermann(m, n):
    if m == 0:
        return n + 1
    elif n == 0:
        return ackermann(m - 1, 1)
    else:
        return ackermann(m - 1, ackermann(m, n - 1))

print(fibonacci(22) - ackermann(3, 4))
```
Output:
```
17586
```
The result of `fibonacci(22) - ackermann(3, 4)` is **17586**.

I implemented the Fibonacci and Ackermann functions in Python.
Then I called `fibonacci(22) - ackermann(3, 4)` and printed the result.
~~~

코드 / 출력을 요청하지 않았다면, 다음 텍스트만 받았을 것입니다:

```
The result of `fibonacci(22) - ackermann(3, 4)` is **17586**.

I implemented the Fibonacci and Ackermann functions in Python.
Then I called `fibonacci(22) - ackermann(3, 4)` and printed the result.
```

## 멀티모달

Gemini는 멀티모달 모델로, 텍스트 외에도 다양한 _모달리티_를 입력받고 생성할 수 있습니다.

### 입력 모달리티

Gemini는 입력으로 다음을 받습니다:
* 그림 (`ImageContent`)
* 동영상 (`VideoContent`)
* 오디오 파일 (`AudioContent`)
* PDF 파일 (`PdfFileContent`)

아래 예제는 텍스트 프롬프트와 이미지를 혼합하는 방법을 보여줍니다:

```java
// LangChain4j 프로젝트의 귀얽고 다채로운 앵무새 마스코트 PNG
String base64Img = b64encoder.encodeToString(readBytes(
  "https://avatars.githubusercontent.com/u/132277850?v=4"));

ChatModel gemini = GoogleAiGeminiChatModel.builder()
    .apiKey(System.getenv("GEMINI_AI_KEY"))
    .modelName("gemini-1.5-flash")
    .build();

ChatResponse response = gemini.chat(
    UserMessage.from(
        ImageContent.from(base64Img, "image/png"),
        TextContent.from("""
            이 로고가 프로젝트 설명과
            잘 어울린다고 생각하시나요?
            """)
    )
);
```

### 이미지 생성 출력

일부 Gemini 모델(`gemini-2.5-flash-image-preview` 등)은 응답의 일부로 이미지를 생성할 수 있습니다. 이미지가 생성되면 `AiMessage` 속성에 저장되고 `GeneratedImageHelper` 유틸리티 클래스를 사용하여 액세스할 수 있습니다.

```java
ChatModel gemini = GoogleAiGeminiChatModel.builder()
    .apiKey("Your API Key")
    .modelName("gemini-2.5-flash-image-preview")
    .build();

ChatResponse response = gemini.chat(UserMessage.from("고해상도의 스튜디오 조명 제품 사진 - 무광 검정의 미니멀리스트 세라믹 커피 머그"));

// 응답에서 생성된 이미지 추출
AiMessage aiMessage = response.aiMessage();
List<Image> generatedImages = GeneratedImageHelper.getGeneratedImages(aiMessage);

if (GeneratedImageHelper.hasGeneratedImages(aiMessage)) {
    System.out.println(generatedImages.size() + "개의 이미지 생성됨");
    System.out.println("텍스트 응답: " + aiMessage.text());

    for (Image image : generatedImages) {
        String base64Data = image.base64Data();
        String mimeType = image.mimeType();
        
        // 이제 이미지를 저장하거나, 표시하거나, 추가로 처리할 수 있습니다
        // 예를 들어 파일로 저장:
        byte[] imageBytes = Base64.getDecoder().decode(base64Data);
        Files.write(Paths.get("generated_image.png"), imageBytes);
    }
} else {
    System.out.println("텍스트 응답: " + aiMessage.text());
}
```

## Thinking

`GoogleAiGeminiChatModel`과 `GoogleAiGeminiStreamingChatModel` 모두
[thinking](https://ai.google.dev/gemini-api/docs/thinking)을 지원합니다.

다음 매개변수도 thinking 동작을 제어합니다:
- `GeminiThinkingConfig.includeThoughts` 및 `thinkingBudget`: thinking을 활성화합니다. 자세한 내용은 [여기](https://ai.google.dev/gemini-api/docs/thinking)를 참조하세요.
- `returnThinking`: `AiMessage.thinking()` 내부에 thinking(사용 가능한 경우)을 반환할지 여부와
  `GoogleAiGeminiStreamingChatModel` 사용 시 `StreamingChatResponseHandler.onPartialThinking()` 및 `TokenStream.onPartialThinking()`
  콜백을 호출할지 여부를 제어합니다.
  기본적으로 비활성화되어 있습니다. 활성화하면 thinking 서명도 `AiMessage.attributes()` 내부에 저장되고 반환됩니다.
- `sendThinking`: 후속 요청에서 `AiMessage`에 저장된 thinking과 서명을 LLM에 전송할지 여부를 제어합니다.
기본적으로 비활성화되어 있습니다.

:::note
`returnThinking`이 설정되지 않고(`null`) `thinkingConfig`가 설정된 경우,
thinking 텍스트가 `AiMessage.text()` 필드 내부의 실제 응답 앞에 추가되고
`StreamingChatResponseHandler.onPartialThinking()` 대신
`StreamingChatResponseHandler.onPartialResponse()`가 호출됩니다.
:::

thinking을 구성하는 방법의 예시입니다:
```java
GeminiThinkingConfig thinkingConfig = GeminiThinkingConfig.builder()
        .includeThoughts(true)
        .thinkingBudget(250)
        .build();

ChatModel model = GoogleAiGeminiChatModel.builder()
        .apiKey(System.getenv("GOOGLE_AI_GEMINI_API_KEY"))
        .modelName("gemini-2.5-flash")
        .thinkingConfig(thinkingConfig)
        .returnThinking(true)
        .sendThinking(true)
        .build();
```

## 더 알아보기

Google AI Gemini 모델에 대해 더 알고 싶으시면 해당
[문서](https://ai.google.dev/gemini-api/docs/models/gemini)를 참조하세요.

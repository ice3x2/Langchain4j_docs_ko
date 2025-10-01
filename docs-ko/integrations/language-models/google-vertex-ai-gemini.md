---
sidebar_position: 8
---

# Google Vertex AI Gemini

Vertex AI는 Google의 대규모 생성 모델에 대한 액세스를 제공하는 Google Cloud의 완전 관리형 AI 개발 플랫폼으로, 이전 세대(PaLM2)와 최신 세대(Gemini)를 모두 포함합니다.

Vertex AI를 활용하려면 먼저 Google Cloud Platform 계정을 만들어야 합니다.

## 시작하기

### Google Cloud 계정 생성

Google Cloud를 처음 사용하는 경우, 다음 페이지의 `Get set up on Google Cloud` 드롭다운 메뉴 아래에 있는 `[create an account]` 버튼을 클릭하여 새 계정을 만들 수 있습니다:

[계정 생성](https://cloud.google.com/vertex-ai/generative-ai/docs/start/quickstarts/quickstart-multimodal#new-to-google-cloud)

### Google Cloud Platform 계정 내에 프로젝트 생성

Google Cloud 계정 내에 새 프로젝트를 생성하고 아래 단계를 따라 Vertex AI API를 활성화합니다:

[새 프로젝트 생성](https://cloud.google.com/vertex-ai/docs/start/cloud-environment#set_up_a_project)

향후 API 호출에 필요하므로 `PROJECT_ID`를 기록해 두세요.

### Google Cloud 인증 전략 선택

애플리케이션이 Google Cloud 서비스 및 API에 인증하는 여러 방법이 있습니다. 예를 들어, [서비스 계정](https://cloud.google.com/docs/authentication/provide-credentials-adc#local-key)을 생성하고 환경 변수 `GOOGLE_APPLICATION_CREDENTIALS`를 자격 증명이 포함된 JSON 파일 경로로 설정할 수 있습니다.

모든 인증 전략은 [여기](https://cloud.google.com/docs/authentication/provide-credentials-adc)에서 확인할 수 있습니다. 하지만 로컬 테스트의 간편함을 위해 `gcloud` 유틸리티를 통한 인증을 사용하겠습니다.

### Google Cloud CLI 설치 (선택 사항)

로컬에서 클라우드 프로젝트에 액세스하려면 [설치 지침](https://cloud.google.com/sdk/docs/install)을 따라 `gcloud` 도구를 설치할 수 있습니다. GNU/Linux 운영 체제의 경우 설치 단계는 다음과 같습니다:

1. SDK 다운로드:

```bash
curl -O https://dl.google.com/dl/cloudsdk/channels/rapid/downloads/google-cloud-cli-467.0.0-linux-x86_64.tar.gz
```

2. 아카이브 추출:

```bash
tar -xf google-cloud-cli-467.0.0-linux-x86_64.tar.gz
```
3. 설치 스크립트 실행:

```bash
cd google-cloud-sdk/
./install.sh
```

4. 다음 명령을 실행하여 기본 프로젝트와 인증 자격 증명을 설정합니다:

```bash
gcloud auth application-default login
```

이 인증 방법은 `vertex-ai` (임베딩 모델, PaLM2)와 `vertex-ai-gemini` (Gemini) 패키지 모두와 호환됩니다.

## 의존성 추가

시작하려면 프로젝트의 `pom.xml`에 다음 의존성을 추가하세요:

```xml
<dependency>
  <groupId>dev.langchain4j</groupId>
  <artifactId>langchain4j-vertex-ai-gemini</artifactId>
  <version>1.6.0-beta12</version>
</dependency>
```

또는 프로젝트의 `build.gradle`에 추가하세요:

```groovy
implementation 'dev.langchain4j:langchain4j-vertex-ai-gemini:1.6.0-beta12'
```

### 예제 코드 시도해보기:

[텍스트 예측을 위한 채팅 모델 사용 예제](https://github.com/langchain4j/langchain4j-examples/blob/main/vertex-ai-gemini-examples/src/main/java/VertexAiGeminiChatModelExamples.java)

[이미지 입력을 사용한 Gemini Pro Vision](https://github.com/langchain4j/langchain4j/blob/657aac9519b57afc04ea434ddcfa70d701923b91/langchain4j-vertex-ai-gemini/src/test/java/dev/langchain4j/model/vertexai/VertexAiGeminiChatModelIT.java#L123)

`PROJECT_ID` 필드는 새 Google Cloud 프로젝트를 생성할 때 설정한 변수를 나타냅니다.

```java
import dev.langchain4j.data.message.AiMessage;
import dev.langchain4j.data.message.ImageContent;
import dev.langchain4j.data.message.TextContent;
import dev.langchain4j.data.message.UserMessage;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.output.Response;
import dev.langchain4j.model.vertexai.gemini.VertexAiGeminiChatModel;

public class GeminiProVisionWithImageInput {

    private static final String PROJECT_ID = "YOUR-PROJECT-ID";
    private static final String LOCATION = "us-central1";
    private static final String MODEL_NAME = "gemini-1.5-flash";
    private static final String CAT_IMAGE_URL = "https://upload.wikimedia.org/" +
        "wikipedia/commons/e/e9/" +
        "Felis_silvestris_silvestris_small_gradual_decrease_of_quality.png";

    public static void main(String[] args) {
        ChatModel visionModel = VertexAiGeminiChatModel.builder()
            .project(PROJECT_ID)
            .location(LOCATION)
            .modelName(MODEL_NAME)
            .build();

        ChatResponse response = visionModel.chat(
            UserMessage.from(
                ImageContent.from(CAT_IMAGE_URL),
                TextContent.from("무엇이 보이나요?")
            )
        );
        
        System.out.println(response.aiMessage().text());
    }
}
```

`VertexAiGeminiStreamingChatModel` 클래스 덕분에 스트리밍도 지원됩니다:

```java
var model = VertexAiGeminiStreamingChatModel.builder()
        .project(PROJECT_ID)
        .location(LOCATION)
        .modelName(GEMINI_1_5_PRO)
        .build();

model.chat("하늘은 왜 파란색인가요?", new StreamingChatResponseHandler() {

    @Override
    public void onPartialResponse(String partialResponse) {
        System.print(partialResponse);
    }

    @Override
    public void onCompleteResponse(ChatResponse completeResponse){
        System.print(completeResponse);
    }

    @Override
    public void onError(Throwable error) {
        error.printStackTrace();
    }
});
```

`LambdaStreamingResponseHandler`의 유틸리티 함수인 `onPartialResponse()`와 `onPartialResponseAndError()` 단축키를 사용할 수 있습니다:

```java
model.chat("하늘은 왜 파란색인가요?", onPartialResponse(System.out::print));
model.chat("하늘은 왜 파란색인가요?", onPartialResponseAndError(System.out::print, Throwable::printStackTrace));
```

### 사용 가능한 모델

| 모델 이름                | 설명                                                                                                                         | 입력                                                  | 속성                                            |
|---------------------------|-------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------|-------------------------------------------------------|
| `gemini-1.5-flash`        | 대량의 고품질, 비용 효율적인 앱을 위한 속도와 효율성을 제공합니다.                                                        | 텍스트, 코드, 이미지, 오디오, 비디오, 오디오가 있는 비디오, PDF | 최대 입력 토큰: 1,048,576, 최대 출력 토큰: 8,192 |
| `gemini-1.5-pro`          | 텍스트 또는 코드 응답을 위한 텍스트 또는 채팅 프롬프트를 지원합니다. 최대 입력 토큰 제한까지 긴 컨텍스트 이해를 지원합니다. | 텍스트, 코드, 이미지, 오디오, 비디오, 오디오가 있는 비디오, PDF | 최대 입력 토큰: 2,097,152, 최대 출력 토큰: 8,192 |
| `gemini-1.0-pro`          | 광범위한 텍스트 전용 작업에 대해 최고 성능을 발휘하는 모델.                                                                      | 텍스트                                                    | 최대 입력 토큰: 32,760, 최대 출력 토큰: 8,192    |
| `gemini-1.0-pro-vision`   | 광범위한 애플리케이션을 처리하기 위한 최고 성능의 이미지 및 비디오 이해 모델.                                    | 텍스트, 이미지, 오디오, 비디오, 오디오가 있는 비디오, PDF       | 최대 입력 토큰: 16,384, 최대 출력 토큰: 2,048    |
| `gemini-1.0-ultra`        | 지시, 코드, 추론을 포함한 복잡한 작업에 최적화된 가장 능력 있는 텍스트 모델.                               | 텍스트                                                    | 최대 입력 토큰: 8,192, 최대 출력 토큰: 2,048     |
| `gemini-1.0-ultra-vision` | 가장 능력 있는 멀티모달 비전 모델. 텍스트, 이미지 및 비디오 공동 입력을 지원하도록 최적화됨.                                | 텍스트, 코드, 이미지, 오디오, 비디오, 오디오가 있는 비디오, PDF | 최대 입력 토큰: 8,192, 최대 출력 토큰: 2,048     |

You can learn more about the models in the [Gemini model documentation page](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/models)

Note that in March 2024, the Ultra version has private access with an allow list. Therefore, you may receive an exception similar to this:

```text
Caused by: io.grpc.StatusRuntimeException:
 FAILED_PRECONDITION: Project `1234567890` is not allowed to use Publisher Model
  `projects/{YOUR_PROJECT_ID}/locations/us-central1/publishers/google/models/gemini-ultra`
```

## Configuration

```java
ChatModel model = VertexAiGeminiChatModel.builder()
    .project(PROJECT_ID)        // your Google Cloud project ID
    .location(LOCATION)         // the region where AI inference should take place
    .modelName(MODEL_NAME)      // the model used
    .logRequests(true)          // log input requests
    .logResponses(true)         // log output responses
    .maxOutputTokens(8192)      // the maximum number of tokens to generate (up to 8192)
    .temperature(0.7)           // temperature (between 0 and 2)
    .topP(0.95)                 // topP (between 0 and 1) — cumulative probability of the most probable tokens
    .topK(3)                    // topK (positive integer) — pick a token among the most probable ones
    .seed(1234)                 // seed for the random number generator
    .maxRetries(2)              // maximum number of retries
    .responseMimeType("application/json") // to get JSON structured outputs
    .responseSchema(/*...*/)    // structured output following the provided schema
    .safetySettings(/*...*/)    // specify safety settings to filter inappropriate content
    .useGoogleSearch(true)      // to ground responses with Google Search results
    .vertexSearchDatastore(name)// to ground responses with data backed documents 
                                // from a custom Vertex AI Search datastore
    .toolCallingMode(/*...*/)   // AUTO (automatic), ANY (from a list of functions), NONE
    .allowedFunctionNames(/*...*/) // when using ANY tool calling mode, 
                                // specify the allowed function names to be called
    .listeners(/*...*/)         // list of listeners to receive model events
    .credentials(credentials)   // custom Google Cloud credentials    
    .build();
```

The same parameters are also available on the streaming chat model.

## More examples

Gemini is a `multimodal` model which accepts text, but also images, audio and video files, as well as PDFs in input.

### Describing the content of an image

```java
ChatModel model = VertexAiGeminiChatModel.builder()
    .project(PROJECT_ID)
    .location(LOCATION)
    .modelName(GEMINI_1_5_PRO)
    .build();

UserMessage userMessage = UserMessage.from(
    ImageContent.from(CAT_IMAGE_URL),
    TextContent.from("\ubb34\uc5c7\uc774 \ubcf4\uc774\ub098\uc694? \ud55c \ub2e8\uc5b4\ub85c \ub300\ub2f5\ud558\uc138\uc694.")
);

ChatResponse response = model.chat(userMessage);
```

The URL can be a web URL, or can point at a file stored in Google Cloud Storage buckets,
like `gs://my-bucket/my-image.png`.

You can also pass the content of an image as Base64 encoded string:

```java
String base64Data = Base64.getEncoder().encodeToString(readBytes(CAT_IMAGE_URL));
UserMessage userMessage = UserMessage.from(
        ImageContent.from(base64Data, "image/png"),
        TextContent.from("\ubb34\uc5c7\uc774 \ubcf4\uc774\ub098\uc694? \ud55c \ub2e8\uc5b4\ub85c \ub300\ub2f5\ud558\uc138\uc694.")
);
```

### Asking questions about a PDF document

```java
var model = VertexAiGeminiChatModel.builder()
    .project(PROJECT_ID)
    .location(LOCATION)
    .modelName(GEMINI_1_5_PRO)
    .logRequests(true)
    .logResponses(true)
    .build();

UserMessage message = UserMessage.from(
    PdfFileContent.from(Paths.get("src/test/resources/gemini-doc-snapshot.pdf").toUri()),
    TextContent.from("Provide a summary of the document")
);

ChatResponse response = model.chat(message);
```

### Tool calling

```java
ChatModel model = VertexAiGeminiChatModel.builder()
        .project(PROJECT_ID)
        .location(LOCATION)
        .modelName(GEMINI_1_5_PRO)
        .build();

ToolSpecification weatherToolSpec = ToolSpecification.builder()
        .name("getWeatherForecast")
        .description("Get the weather forecast for a location")
        .parameters(JsonObjectSchema.builder()
                .addStringProperty("location", "the location to get the weather forecast for")
                .required("location")
                .build())
        .build();

ChatRequest request = ChatRequest.builder()
        .messages(UserMessage.from("What is the weather in Paris?"))
        .toolSpecifications(weatherToolSpec)
        .build();

ChatResponse response = model.chat(request);
```

The model will reply back with a tool execution request instead of a text message.
Your responsibility will be to provide the model with the response of that execution request,
by sending a `ToolExecutionResultMessage` back to the model.
The model will then be able to reply with a text response.

Parallel function calling is also supported, when the model asks to make multiple tool execution requests in a single response.

### Tool support with AiServices

You can use `AiServices` to create your own assistants powered by tools.
The following example shows a `Calculator` tool to do some math calculations,
an `Assistant` interface to specify the contract of our assistant,
then we configure `AiServices` to use Gemini, with a chat memory, and the calculator tool.

```java
static class Calculator {
    @Tool("Adds two given numbers")
    double add(double a, double b) {
        return a + b;
    }

    @Tool("Multiplies two given numbers")
    String multiply(double a, double b) {
        return String.valueOf(a * b);
    }
}

interface Assistant {
    String chat(String userMessage);
}

Calculator calculator = new Calculator();

Assistant assistant = AiServices.builder(Assistant.class)
        .chatModel(model)
        .chatMemory(MessageWindowChatMemory.withMaxMessages(10))
        .tools(calculator)
        .build();

String answer = assistant.chat("How much is 74589613588 + 4786521789?");
```

### Grounding responses with Google Search results

LLMs don't necessarily know tha answer to all possible questions!
It's even more the case for recent events or information that have happened past the end of their last training.
It's possible to _ground_ Gemini's answers with fresh results from Google Search results:

```java
var modelWithSearch = VertexAiGeminiChatModel.builder()
    .project(PROJECT_ID)
    .location(LOCATION)
    .modelName("gemini-1.5-flash-001")
    .useGoogleSearch(true)
    .build();

String resp = modelWithSearch.chat("어제 파리 생제르망의 축구 경기 점수는 얼마인가요?");
```

### Vertex AI Search 결과로 응답 근거 제공

비공개 내부 정보, 문서, 데이터를 사용할 때는
[Vertex AI Search 데이터스토어](https://cloud.google.com/generative-ai-app-builder/docs/create-data-store-es)를 사용하여 해당 문서를 보관할 수 있습니다.
그런 다음 해당 문서로 Gemini의 답변에 근거를 제공할 수 있습니다:

```java
var modelWithSearch = VertexAiGeminiChatModel.builder()
    .project(PROJECT_ID)
    .location(LOCATION)
    .modelName("gemini-1.5-flash-001")
    .vertexSearchDatastore("name_of_the_datastore")
    .build();
```

### JSON 구조화 출력

Gemini가 유효한 JSON 출력만 반환하도록 요청할 수 있습니다:

```java
var modelWithResponseMimeType = VertexAiGeminiChatModel.builder()
    .project(PROJECT_ID)
    .location(LOCATION)
    .modelName("gemini-1.5-flash-001")
    .responseMimeType("application/json")
    .build();

String userMessage = "Klaus Heisler의 이름과 성을 포함한 두 필드로 이루어진 JSON을 반환하세요.";
String jsonResponse = modelWithResponseMimeType.chat(userMessage).content().text();
// {"name": "Klaus", "surname": "Heisler"}
```

### JSON 스키마를 사용한 엄격한 JSON 구조화 출력

`responseMimeType("application/json)`을 사용해도 프롬프트가 원하는 JSON 출력을 정확히 설명하지 않았다면
모델은 여전히 응답 방식에서 약간 창의적일 수 있습니다.
더 엄격한 JSON 구조화 출력을 보장하려면 응답에 대한 JSON 스키마를 지정할 수 있습니다:

```java
Schema schema = Schema.newBuilder()
    .setType(Type.OBJECT)
    .putProperties("name", Schema.newBuilder()
        .setType(Type.STRING)
        .build())
    .putProperties("address", Schema.newBuilder()
        .setType(Type.OBJECT)
        .putProperties("street", 
            Schema.newBuilder().setType(Type.STRING).build())
        .putProperties("zipcode",
           Schema.newBuilder().setType(Type.STRING).build())
    .build())
.build();

var model = VertexAiGeminiChatModel.builder()
    .project(PROJECT_ID)
    .location(LOCATION)
    .modelName(GEMINI_1_5_PRO)
    .responseMimeType("application/json")
    .responseSchema(Schema)
    .build();
```

편의 메서드를 사용하면 Java 클래스에 대한 스키마를 생성할 수 있습니다:

```java
class Artist {
    public String artistName;
    int artistAge;
    protected boolean artistAdult;
    private String artistAddress;
    public Pet[] pets;
}

class Pet {
    public String name;
}

Schema schema = SchemaHelper.fromClass(Artist.class);

var model = VertexAiGeminiChatModel.builder()
    .project(PROJECT_ID)
    .location(LOCATION)
    .modelName(GEMINI_1_5_PRO)
    .responseMimeType("application/json")
    .responseSchema(schema)
    .build();
```

다른 메서드를 사용하면 JSON 스키마 문자열에서 스키마를 만들 수 있습니다:
`SchemaHelper.fromJson(...)`.

Gemini는 구조화 출력으로 JSON 객체와 배열을 모두 지원하지만,
출력으로 JSON 문자열 enum의 특별한 경우도 있으며,
이는 Gemini에게 분류 작업을 수행하도록 요청할 때 특히 흥미롭습니다
(감정 분석과 같은):

```java
var model = VertexAiGeminiChatModel.builder()
    .project(PROJECT_ID)
    .location(LOCATION)
    .modelName(GEMINI_1_5_PRO)
    .logRequests(true)
    .logResponses(true)
    .responseSchema(Schema.newBuilder()
        .setType(Type.STRING)
        .addAllEnum(Arrays.asList("POSITIVE", "NEUTRAL", "NEGATIVE"))
        .build())
    .build();
```

이 경우 암시적 응답 MIME 타입은 `text/x.enum`으로 설정됩니다
(이는 공식적으로 등록된 MIME 타입이 아닙니다).

### 안전 설정 지정

해로운 콘텐츠를 필터링하거나 차단하려면 다양한 임계값 수준으로 안전 설정을 설정할 수 있습니다:

```java
HashMap<HarmCategory, SafetyThreshold> safetySettings = new HashMap<>();
safetySettings.put(HARM_CATEGORY_HARASSMENT, BLOCK_LOW_AND_ABOVE);
safetySettings.put(HARM_CATEGORY_DANGEROUS_CONTENT, BLOCK_ONLY_HIGH);
safetySettings.put(HARM_CATEGORY_SEXUALLY_EXPLICIT, BLOCK_MEDIUM_AND_ABOVE);

var model = VertexAiGeminiChatModel.builder()
    .project(PROJECT_ID)
    .location(LOCATION)
    .modelName("gemini-1.5-flash-001")
    .safetySettings(safetySettings)
    .logRequests(true)
    .logResponses(true)
    .build();
```

### 사용자 지정 인증

사용자 지정 Google Cloud 자격 증명을 제공할 수 있습니다:

```java
import com.google.auth.oauth2.GoogleCredentials;
import java.io.FileInputStream;

GoogleCredentials credentials = GoogleCredentials.fromStream(
    new FileInputStream("path/to/service-account-key.json"));

var model = VertexAiGeminiChatModel.builder()
    .project(PROJECT_ID)
    .location(LOCATION)
    .modelName("gemini-1.5-flash-001")
    .credentials(credentials)
    .build();
```

## 참조

[사용 가능한 위치](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/locations#available-regions)

[멀티모달 기능](https://cloud.google.com/vertex-ai/generative-ai/docs/multimodal/overview#multimodal_models)


## 예제

- [Google Vertex AI Gemini Examples](https://github.com/langchain4j/langchain4j-examples/tree/main/vertex-ai-gemini-examples/src/main/java)

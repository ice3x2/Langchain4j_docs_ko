---
sidebar_position: 3
---

# Azure OpenAI

:::note

이는 Microsoft의 Azure SDK를 사용하는 `Azure OpenAI` 통합에 대한 문서로, 고급 Azure 인증 메커니즘을 포함하여 Microsoft Java 스택을 사용하는 경우 가장 잘 작동합니다.

LangChain4j는 채팅 모델 사용을 위해 OpenAI와 4가지 다른 통합을 제공하며, 이것은 3번째입니다:

- [OpenAI](/integrations/language-models/open-ai)는 OpenAI REST API의 사용자 정의 Java 구현을 사용하며, Quarkus(Quarkus REST 클라이언트 사용) 및 Spring(Spring의 RestClient 사용)에서 가장 잘 작동합니다.
- [OpenAI Official SDK](/integrations/language-models/open-ai-official)는 공식 OpenAI Java SDK를 사용합니다.
- [Azure OpenAI](/integrations/language-models/azure-open-ai)는 Microsoft의 Azure SDK를 사용하며, 고급 Azure 인증 메커니즘을 포함하여 Microsoft Java 스택을 사용하는 경우 가장 잘 작동합니다.
- [GitHub Models](/integrations/language-models/github-models)는 Azure AI Inference API를 사용하여 GitHub Models에 접근합니다.

:::

Azure OpenAI는 [Azure OpenAI Java SDK](https://learn.microsoft.com/en-us/java/api/overview/azure/ai-openai-readme)를 사용하여 Azure에서 호스팅되는 OpenAI의 언어 모델(`gpt-4`, `gpt-4o` 등)을 제공합니다.

## Azure OpenAI 문서

- [Azure OpenAI 문서](https://learn.microsoft.com/en-us/azure/ai-services/openai/)

## Maven 의존성

### 일반 Java

`langchain4j-azure-open-ai` 라이브러리는 Maven Central에서 사용할 수 있습니다.

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-azure-open-ai</artifactId>
    <version>1.6.0</version>
</dependency>
```

### Spring Boot

Spring Boot 스타터를 사용하면 `langchain4j-azure-open-ai` 라이브러리를 더 쉽게 구성할 수 있습니다.

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-azure-open-ai-spring-boot-starter</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```

:::note
Azure OpenAI 모델을 사용하기 전에 먼저 [배포](https://learn.microsoft.com/en-us/azure/ai-services/openai/how-to/create-resource?pivots=web-portal)해야 합니다.
:::

## API 키로 `AzureOpenAiChatModel` 생성하기

### 일반 Java

```java
ChatModel model = AzureOpenAiChatModel.builder()
        .endpoint(System.getenv("AZURE_OPENAI_URL"))
        .apiKey(System.getenv("AZURE_OPENAI_KEY"))
        .deploymentName("gpt-4o")
        ...
        .build();
```

이렇게 하면 지정된 엔드포인트, API 키 및 배포 이름으로 `AzureOpenAiChatModel` 인스턴스가 생성됩니다.
다른 매개변수는 빌더에서 값을 제공하여 사용자 정의할 수 있습니다.

### Spring Boot

`application.properties`에 추가:
```properties
langchain4j.azure-open-ai.chat-model.endpoint=${AZURE_OPENAI_URL}
langchain4j.azure-open-ai.chat-model.service-version=...
langchain4j.azure-open-ai.chat-model.api-key=${AZURE_OPENAI_KEY}
langchain4j.azure-open-ai.chat-model.non-azure-api-key=${OPENAI_API_KEY}
langchain4j.azure-open-ai.chat-model.deployment-name=gpt-4o
langchain4j.azure-open-ai.chat-model.max-tokens=...
langchain4j.azure-open-ai.chat-model.temperature=...
langchain4j.azure-open-ai.chat-model.top-p=
langchain4j.azure-open-ai.chat-model.logit-bias=...
langchain4j.azure-open-ai.chat-model.user=
langchain4j.azure-open-ai.chat-model.stop=...
langchain4j.azure-open-ai.chat-model.presence-penalty=...
langchain4j.azure-open-ai.chat-model.frequency-penalty=...
langchain4j.azure-open-ai.chat-model.seed=...
langchain4j.azure-open-ai.chat-model.strict-json-schema=...
langchain4j.azure-open-ai.chat-model.timeout=...
langchain4j.azure-open-ai.chat-model.max-retries=...
langchain4j.azure-open-ai.chat-model.log-requests-and-responses=...
langchain4j.azure-open-ai.chat-model.user-agent-suffix=
langchain4j.azure-open-ai.chat-model.custom-headers=...
```
위 매개변수 중 일부에 대한 설명은 [여기](https://learn.microsoft.com/en-us/azure/ai-services/openai/reference#completions)를 참조하세요.

이 구성은 `AzureOpenAiChatModel` 빈을 생성하며(기본 모델 매개변수 사용),
[AI 서비스](/tutorials/spring-boot-integration/#langchain4j-spring-boot-starter)에서 사용하거나 필요한 곳에 autowire할 수 있습니다. 예를 들어:

```java
@RestController
class ChatModelController {

    ChatModel chatModel;

    ChatModelController(ChatModel chatModel) {
        this.chatModel = chatModel;
    }

    @GetMapping("/model")
    public String model(@RequestParam(value = "message", defaultValue = "Hello") String message) {
        return chatModel.chat(message);
    }
}
```

## Azure 자격 증명으로 `AzureOpenAiChatModel` 생성하기

API 키는 몇 가지 보안 문제가 있을 수 있습니다(커밋될 수 있고, 전달될 수 있는 등).
보안을 강화하려면 대신 Azure 자격 증명을 사용하는 것이 좋습니다.
이를 위해서는 프로젝트에 `azure-identity` 의존성을 추가해야 합니다.

```xml
<dependency>
    <groupId>com.azure</groupId>
    <artifactId>azure-identity</artifactId>
    <scope>compile</scope>
</dependency>
```

그런 다음 [DefaultAzureCredentialBuilder](https://learn.microsoft.com/en-us/java/api/com.azure.identity.defaultazurecredentialbuilder?view=azure-java-stable) API를 사용하여 `AzureOpenAiChatModel`을 생성할 수 있습니다:  

```java
ChatModel model = AzureOpenAiChatModel.builder()
        .deploymentName("gpt-4o")
        .endpoint(System.getenv("AZURE_OPENAI_URL"))
        .tokenCredential(new DefaultAzureCredentialBuilder().build())
        .build();
```

:::note
관리 ID를 사용하여 모델을 배포해야 한다는 점에 주의하세요. 자세한 내용은 [Azure CLI 배포 스크립트](https://github.com/langchain4j/langchain4j-examples/blob/main/azure-open-ai-examples/src/main/script/deploy-azure-openai-security.sh)를 확인하세요.
:::

## 도구

"함수 호출"이라고도 알려진 도구가 지원되며, 병렬 도구 호출을 포함하여 모델이 Java 코드 내의 메서드를 호출할 수 있습니다.
"함수 호출"은 OpenAI 문서에 [여기](https://platform.openai.com/docs/guides/function-calling)에 설명되어 있습니다.

:::note
LangChain4j에서 "함수 호출"을 사용하는 방법에 대한 완전한 튜토리얼이 [여기](/tutorials/tools/)에 있습니다.
:::

함수는 `ToolSpecification` 클래스를 사용하거나, 다음 예제와 같이 `@Tool` 어노테이션을 사용하여 더 쉽게 지정할 수 있습니다:

```java
class StockPriceService {

    private Logger log = Logger.getLogger(StockPriceService.class.getName());

    @Tool("회사 티커로 주가 조회")
    public double getStockPrice(@P("회사 티커") String ticker) {
        log.info(티커 + "의 주가를 조회합니다");
        if (Objects.equals(ticker, "MSFT")) {
            return 400.0;
        } else {
            return 0.0;
        }
    }
}
```

그런 다음 AI `Assistant`에서 `StockPriceService`를 다음과 같이 사용할 수 있습니다:

```java

interface Assistant {
    String chat(String userMessage);
}

public class Demo {
    String functionCalling(Model model) {
        String question = "현재 Microsoft 주가가 $450보다 높은가요?";
        StockPriceService stockPriceService = new StockPriceService();

        Assistant assistant = AiServices.builder(Assistant.class)
                .chatModel(model)
                .tools(stockPriceService)
                .build();

        String answer = assistant.chat(question);

        model.addAttribute("answer", answer);
        return "demo";
    }
}
```

## 구조화된 출력

구조화된 출력은 모델의 응답이 JSON 스키마를 준수하도록 보장합니다.

:::note
LangChain4j에서 구조화된 출력 사용에 대한 문서는 [여기](/tutorials/structured-outputs)에서 확인할 수 있으며, 아래 섹션에서는 Azure OpenAI에 특화된 정보를 찾을 수 있습니다.
:::

JSON 스키마 준수를 강제하려면 `strictJsonSchema` 매개변수를 `true`로 설정하여 모델을 구성해야 합니다:

```java
ChatModel model = AzureOpenAiChatModel.builder()
        .endpoint(System.getenv("AZURE_OPENAI_URL"))
        .apiKey(System.getenv("AZURE_OPENAI_KEY"))
        .deploymentName("gpt-4o")
        .strictJsonSchema(true)
        .supportedCapabilities(Set.of(RESPONSE_FORMAT_JSON_SCHEMA))
        .build();
```

:::note
`strictJsonSchema`가 `false`로 설정되고 JSON 스키마를 제공하면 모델은 여전히 스키마를 준수하는 응답을 생성하려고 시도하지만, 응답이 스키마를 준수하지 않아도 실패하지 않습니다. 이렇게 하는 이유 중 하나는 더 나은 성능을 위해서입니다.
:::

아래에 자세히 설명된 대로 이 모델을 고수준 `Assistant` API 또는 저수준 `ChatModel` API와 함께 사용할 수 있습니다.
고수준 `Assistant` API와 함께 사용할 때는 JSON 스키마로 구조화된 출력을 활성화하기 위해 `supportedCapabilities(Set.of(RESPONSE_FORMAT_JSON_SCHEMA))`를 구성합니다.

### 고수준 `Assistant` API 사용하기

이전 섹션의 도구와 마찬가지로 구조화된 출력은 AI `Assistant`와 함께 자동으로 사용할 수 있습니다:

```java

interface PersonAssistant {
    Person extractPerson(String message);
}

class Person {
    private final String name;
    private final List<String> favouriteColors;

    public Person(String name, List<String> favouriteColors) {
        this.name = name;
        this.favouriteColors = favouriteColors;
    }

    public String getName() {
        return name;
    }

    public List<String> getFavouriteColors() {
        return favouriteColors;
    }
}
```

이 `Assistant`는 다음 예제와 같이 응답이 `Person` 클래스에 해당하는 JSON 스키마를 준수하도록 합니다:

```java
String question = "Julien은 파란색, 흰색, 빨간색을 좋아합니다";

PersonAssistant assistant = AiServices.builder(PersonAssistant.class)
                .chatModel(chatModel)
                .build();

Person person = assistant.extractPerson(question);
```

### 저수준 `ChatModel` API 사용하기

이는 고수준 API와 비슷한 프로세스이지만, 이번에는 JSON 스키마를 수동으로 구성하고 JSON 응답을 Java 객체에 매핑해야 합니다.

모델이 구성되면 각 요청에 대해 `ChatRequest` 객체에 JSON 스키마를 지정해야 합니다.
그러면 모델이 다음 예제와 같이 스키마를 준수하는 응답을 생성합니다:

```java
ChatRequest chatRequest = ChatRequest.builder()
    .messages(UserMessage.from("Julien은 파란색, 흰색, 빨간색을 좋아합니다"))
    .responseFormat(ResponseFormat.builder()
        .type(JSON)
        .jsonSchema(JsonSchema.builder()
            .name("Person")
            .rootElement(JsonObjectSchema.builder()
                .addStringProperty("name")
                .addProperty("favouriteColors", JsonArraySchema.builder()
                    .items(new JsonStringSchema())
                    .build())
                .required("name", "favouriteColors")
                .build())
            .build())
        .build())
    .build();

String answer = chatModel.chat(chatRequest).aiMessage().text();
```

이 예제에서 `answer`는 다음과 같습니다:
```json
{
  "name": "Julien",
  "favouriteColors": ["blue", "white", "red"]
}
```

이 JSON 응답은 일반적으로 Jackson과 같은 라이브러리를 사용하여 Java 객체로 역직렬화됩니다.

## 결과를 스트리밍하기 위한 `AzureOpenAiStreamingChatModel` 생성

이 구현은 위의 `AzureOpenAiChatModel`과 유사하지만 토큰 단위로 응답을 스트리밍합니다.

### 일반 Java
```java
StreamingChatModel model = AzureOpenAiStreamingChatModel.builder()
        .endpoint(System.getenv("AZURE_OPENAI_URL"))
        .apiKey(System.getenv("AZURE_OPENAI_KEY"))
        .deploymentName("gpt-4o")
        ...
        .build();
```

### Spring Boot
`application.properties`에 추가:
```properties
langchain4j.azure-open-ai.streaming-chat-model.endpoint=${AZURE_OPENAI_URL}
langchain4j.azure-open-ai.streaming-chat-model.service-version=...
langchain4j.azure-open-ai.streaming-chat-model.api-key=${AZURE_OPENAI_KEY}
langchain4j.azure-open-ai.streaming-chat-model.deployment-name=gpt-4o
langchain4j.azure-open-ai.streaming-chat-model.max-tokens=...
langchain4j.azure-open-ai.streaming-chat-model.temperature=...
langchain4j.azure-open-ai.streaming-chat-model.top-p=...
langchain4j.azure-open-ai.streaming-chat-model.logit-bias=...
langchain4j.azure-open-ai.streaming-chat-model.user=...
langchain4j.azure-open-ai.streaming-chat-model.stop=...
langchain4j.azure-open-ai.streaming-chat-model.presence-penalty=...
langchain4j.azure-open-ai.streaming-chat-model.frequency-penalty=...
langchain4j.azure-open-ai.streaming-chat-model.seed=...
langchain4j.azure-open-ai.streaming-chat-model.timeout=...
langchain4j.azure-open-ai.streaming-chat-model.max-retries=...
langchain4j.azure-open-ai.streaming-chat-model.log-requests-and-responses=...
langchain4j.azure-open-ai.streaming-chat-model.user-agent-suffix=...
langchain4j.azure-open-ai.streaming-chat-model.customHeaders=...
```


## 오디오 전사

Azure OpenAI는 이제 오디오 전사를 지원하여 Azure에 호스팅된 최첨단 모델을 사용하여 오디오 파일의 음성 언어를 텍스트로 변환할 수 있습니다.

### Maven 의존성

오디오 전사 기능은 기본 `langchain4j-azure-open-ai` 패키지에 포함되어 있습니다:

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-azure-open-ai</artifactId>
    <version>1.6.0</version>
</dependency>
```

### 일반 Java 사용법

`AzureOpenAiAudioTranscriptionModel`로 오디오 파일을 전사할 수 있습니다:

```java
import dev.langchain4j.data.audio.Audio;
import dev.langchain4j.model.audio.AudioTranscriptionRequest;
import dev.langchain4j.model.audio.AudioTranscriptionResponse;
import java.io.File;
import java.nio.file.Files;

AzureOpenAiAudioTranscriptionModel model = AzureOpenAiAudioTranscriptionModel.builder()
    .endpoint(System.getenv("AZURE_OPENAI_URL"))
    .apiKey(System.getenv("AZURE_OPENAI_KEY"))
    .deploymentName("오디오-모델-배포-이름") // 예: "whisper"
    .build();

// 오디오 파일을 바이너리 데이터로 읽기
File audioFile = new File("path/to/audio-file.wav");
byte[] audioData = Files.readAllBytes(audioFile.toPath());

// 바이너리 데이터로 Audio 객체 생성
Audio audio = Audio.builder()
    .binaryData(audioData)
    .build();

// 전사 요청 생성
AudioTranscriptionRequest request = AudioTranscriptionRequest.builder()
    .audio(audio)
    .prompt("이 오디오 파일에는 ...이 포함되어 있습니다") // 선택 사항
    .language("en") // 선택 사항
    .temperature(0.0) // 선택 사항
    .build();

// 오디오 전사
AudioTranscriptionResponse response = model.transcribe(request);
String transcript = response.text();
System.out.println(transcript);
```

### 참고 사항

- **배포**: Azure OpenAI 리소스에 오디오 전사 모델(Whisper 등)을 배포해야 합니다. 자세한 내용은 [Azure OpenAI 문서](https://learn.microsoft.com/en-us/azure/ai-services/openai/)를 참조하세요.
- **지원 형식**: WAV, MP3, FLAC과 같은 일반적인 오디오 형식을 지원합니다.
- **할당량 및 가격**: 오디오 전사는 Azure 구독에서 리소스를 소비합니다. Azure 포털에서 해당 할당량 및 가격을 검토하세요.


## 예제

- [Azure OpenAI 예제](https://github.com/langchain4j/langchain4j-examples/tree/main/azure-open-ai-examples/src/main/java)
- [AzureOpenAiSecurityExamples](https://github.com/langchain4j/langchain4j-examples/blob/main/azure-open-ai-examples/src/main/java/AzureOpenAiSecurityExamples.java) 및 [Azure CLI 배포 스크립트](https://github.com/langchain4j/langchain4j-examples/blob/main/azure-open-ai-examples/src/main/script/deploy-azure-openai-security.sh)

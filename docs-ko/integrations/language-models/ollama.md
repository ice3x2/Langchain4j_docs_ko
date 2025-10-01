---
sidebar_position: 14
---

# Ollama

### Ollama란 무엇인가요?

Ollama는 사용자가 대규모 언어 모델을 로컬에서(CPU 및 GPU 모드에서) 쉽게 설정하고 실행할 수 있도록 하는 고급 AI 도구입니다.
Ollama를 사용하면 Llama 2와 같은 강력한 언어 모델을 활용할 수 있으며 자신만의 모델을 사용자 정의하고 생성할 수도 있습니다.
Ollama는 모델 가중치, 구성 및 데이터를 Modelfile로 정의된 단일 패키지로 번들링합니다.
GPU 사용을 포함한 설정 및 구성 세부 사항을 최적화합니다.

Ollama에 대한 자세한 내용은 다음을 확인하세요:

- https://ollama.ai/
- https://github.com/jmorganca/ollama

### 발표 영상

[Docker Con 23](https://www.dockercon.com/2023/program)에서 이 프레젠테이션을 시청하세요:

<iframe width="640" height="480" src="https://www.youtube.com/embed/yPuhGtJT55o" title="Introducing Docker’s Generative AI and Machine Learning Stack (DockerCon 2023)" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>

[Code to the Moon](https://www.youtube.com/@codetothemoon)의 소개 영상을 시청하세요:

<iframe width="640" height="480" src="https://www.youtube.com/embed/jib1wjgIaa4" title="this open source project has a bright future" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>

### 시작하기

시작하려면 프로젝트의 `pom.xml`에 다음 의존성을 추가하세요:

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-ollama</artifactId>
    <version>1.6.0</version>
</dependency>

<dependency>
    <groupId>org.testcontainers</groupId>
    <artifactId>ollama</artifactId>
    <version>1.19.1</version>
</dependency>
```

Ollama가 testcontainers에서 실행될 때 간단한 채팅 예제 코드를 시도해보세요:

```java
import com.github.dockerjava.api.DockerClient;
import com.github.dockerjava.api.model.Image;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.ollama.OllamaChatModel;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.testcontainers.DockerClientFactory;
import org.testcontainers.containers.Container;
import org.testcontainers.ollama.OllamaContainer;
import org.testcontainers.utility.DockerImageName;

import java.io.IOException;
import java.util.List;

public class OllamaChatExample {

  private static final Logger log = LoggerFactory.getLogger(OllamaChatExample.class);

  static final String OLLAMA_IMAGE = "ollama/ollama:latest";
  static final String TINY_DOLPHIN_MODEL = "tinydolphin";
  static final String DOCKER_IMAGE_NAME = "tc-ollama/ollama:latest-tinydolphin";

  public static void main(String[] args) {
    // Create and start the Ollama container
    DockerImageName dockerImageName = DockerImageName.parse(OLLAMA_IMAGE);
    DockerClient dockerClient = DockerClientFactory.instance().client();
    List<Image> images = dockerClient.listImagesCmd().withReferenceFilter(DOCKER_IMAGE_NAME).exec();
    OllamaContainer ollama;
    if (images.isEmpty()) {
        ollama = new OllamaContainer(dockerImageName);
    } else {
        ollama = new OllamaContainer(DockerImageName.parse(DOCKER_IMAGE_NAME).asCompatibleSubstituteFor(OLLAMA_IMAGE));
    }
    ollama.start();

    // Pull the model and create an image based on the selected model.
    try {
        log.info("'{}' 모델 풀링을 시작합니다... 몇 분 정도 걸릴 수 있습니다...", TINY_DOLPHIN_MODEL);
        Container.ExecResult r = ollama.execInContainer("ollama", "pull", TINY_DOLPHIN_MODEL);
        log.info("모델 풀링이 완료되었습니다! {}", r);
    } catch (IOException | InterruptedException e) {
        throw new RuntimeException("모델 풀링 중 오류 발생", e);
    }
    ollama.commitToImage(DOCKER_IMAGE_NAME);

    // Build the ChatModel
    ChatModel model = OllamaChatModel.builder()
            .baseUrl(ollama.getEndpoint())
            .temperature(0.0)
            .logRequests(true)
            .logResponses(true)
            .modelName(TINY_DOLPHIN_MODEL)
            .build();

    // Example usage
    String answer = model.chat("Provide 3 short bullet points explaining why Java is awesome");
    System.out.println(answer);

    // Stop the Ollama container
    ollama.stop();
  }
}

```

If your Ollama runs locally, you can also try below chat example code:

```java
class OllamaChatLocalModelTest {
  static String MODEL_NAME = "llama3.2"; // 다른 로컬 Ollama 모델 이름을 시도해보세요
  static String BASE_URL = "http://localhost:11434"; // 로컬 Ollama 베이스 URL

  public static void main(String[] args) {
      ChatModel model = OllamaChatModel.builder()
              .baseUrl(BASE_URL)
              .modelName(MODEL_NAME)
              .build();
      String answer = model.chat("중국의 상위 10개 도시를 나열하세요");
      System.out.println(answer);

      model = OllamaChatModel.builder()
              .baseUrl(BASE_URL)
              .modelName(MODEL_NAME)
              .responseFormat(JSON)
              .build();

      String json = model.chat("미국의 상위 10개 도시를 나열하세요");
      System.out.println(json);
    }
}
```

Ollama가 testcontainers에서 실행될 때 간단한 스트리밍 채팅 예제 코드를 시도해보세요:

```java
import com.github.dockerjava.api.DockerClient;
import com.github.dockerjava.api.model.Image;
import dev.langchain4j.data.message.AiMessage;
import dev.langchain4j.model.chat.response.StreamingChatResponseHandler;
import dev.langchain4j.model.chat.StreamingChatModel;
import dev.langchain4j.model.ollama.OllamaStreamingChatModel;
import dev.langchain4j.model.output.Response;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.testcontainers.DockerClientFactory;
import org.testcontainers.containers.Container;
import org.testcontainers.ollama.OllamaContainer;
import org.testcontainers.utility.DockerImageName;

import java.io.IOException;
import java.util.List;
import java.util.concurrent.CompletableFuture;

public class OllamaStreamingChatExample {

  private static final Logger log = LoggerFactory.getLogger(OllamaStreamingChatExample.class);

  static final String OLLAMA_IMAGE = "ollama/ollama:latest";
  static final String TINY_DOLPHIN_MODEL = "tinydolphin";
  static final String DOCKER_IMAGE_NAME = "tc-ollama/ollama:latest-tinydolphin";

  public static void main(String[] args) {
    DockerImageName dockerImageName = DockerImageName.parse(OLLAMA_IMAGE);
    DockerClient dockerClient = DockerClientFactory.instance().client();
    List<Image> images = dockerClient.listImagesCmd().withReferenceFilter(DOCKER_IMAGE_NAME).exec();
    OllamaContainer ollama;
    if (images.isEmpty()) {
        ollama = new OllamaContainer(dockerImageName);
    } else {
        ollama = new OllamaContainer(DockerImageName.parse(DOCKER_IMAGE_NAME).asCompatibleSubstituteFor(OLLAMA_IMAGE));
    }
    ollama.start();
    try {
        log.info("'{}' 모델 풀링을 시작합니다... 몇 분 정도 걸릴 수 있습니다...", TINY_DOLPHIN_MODEL);
        Container.ExecResult r = ollama.execInContainer("ollama", "pull", TINY_DOLPHIN_MODEL);
        log.info("모델 풀링이 완료되었습니다! {}", r);
    } catch (IOException | InterruptedException e) {
        throw new RuntimeException("모델 풀링 중 오류 발생", e);
    }
    ollama.commitToImage(DOCKER_IMAGE_NAME);

    StreamingChatModel model = OllamaStreamingChatModel.builder()
            .baseUrl(ollama.getEndpoint())
            .temperature(0.0)
            .logRequests(true)
            .logResponses(true)
            .modelName(TINY_DOLPHIN_MODEL)
            .build();

    String userMessage = "Java와 AI에 대한 100단어의 시를 작성하세요";

    CompletableFuture<ChatResponse> futureResponse = new CompletableFuture<>();
    model.chat(userMessage, new StreamingChatResponseHandler() {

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
    ollama.stop();
  }
}
```

Ollama가 로컬에서 실행되는 경우 아래 스트리밍 채팅 예제 코드도 시도해볼 수 있습니다:
```java
class OllamaStreamingChatLocalModelTest {
  static String MODEL_NAME = "llama3.2"; // 다른 로컬 Ollama 모델 이름을 시도해보세요
  static String BASE_URL = "http://localhost:11434"; // 로컬 Ollama 베이스 URL

  public static void main(String[] args) {
      StreamingChatModel model = OllamaStreamingChatModel.builder()
              .baseUrl(BASE_URL)
              .modelName(MODEL_NAME)
              .temperature(0.0)
              .build();
      String userMessage = "Java와 AI에 대한 100단어의 시를 작성하세요";

      CompletableFuture<ChatResponse> futureResponse = new CompletableFuture<>();
      model.chat(userMessage, new StreamingChatResponseHandler() {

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

### 매개변수

`OllamaChatModel`과 `OllamaStreamingChatModel` 클래스는 빌더 패턴을 사용하여 다음 매개변수로
인스턴스화할 수 있습니다:

| 매개변수                  | 설명                                                                                                                                                                       | 타입                      | 예제                     |
|----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|-----------------------------|
| `httpClientBuilder`        | [사용자 지정 HTTP 클라이언트](https://docs.langchain4j.dev/tutorials/customizable-http-client) 참조                                                                                   | `HttpClientBuilder`       |                             |
| `baseUrl`                  | Ollama 서버의 베이스 URL입니다.                                                                                                                                                    | `String`                  | http://localhost:11434      |
| `defaultRequestParameters` |                                                                                                                                                                                   | `ChatRequestParameters`   |                             |
| `modelName`                | Ollama 서버에서 사용할 모델 이름입니다.                                                                                                                                  | `String`                  |                             |
| `temperature`              | 생성된 응답의 무작위성을 제어합니다. 높은 값(예: 1.0)은 더 다양한 출력을 만들고, 낮은 값(예: 0.2)은 더 결정적인 응답을 생성합니다. | `Double`                  |                             |
| `topK`                     | 생성 중 각 단계에서 고려할 가장 높은 확률의 토큰 수를 지정합니다.                                                                                   | `Integer`                 |                             |
| `topP`                     | 상위 토큰의 누적 확률에 대한 임계값을 설정하여 생성된 응답의 다양성을 제어합니다.                                                            | `Double`                  |                             |
| `mirostat`                 |                                                                                                                                                                                   | `Integer`                 |                             |
| `mirostatEta`              |                                                                                                                                                                                   | `Double`                  |                             |
| `mirostatTau`              |                                                                                                                                                                                   | `Double`                  |                             |
| `repeatLastN`              |                                                                                                                                                                                   | `Integer`                 |                             |
| `repeatPenalty`            | 생성된 출력에서 유사한 토큰을 반복하는 모델에 패널티를 부여합니다.                                                                                                         | `Double`                  |                             |
| `seed`                     | 생성된 응답의 재현 가능성을 위한 랜덤 시드를 설정합니다.                                                                                                                  | `Integer`                 |                             |
| `numPredict`               | 각 입력 프롬프트에 대해 생성할 예측 수입니다.                                                                                                                      | `Integer`                 |                             |
| `numCtx`                   |                                                                                                                                                                                   | `Integer`                 |                             |
| `stop`                     | 생성되면 응답의 끝을 표시하는 문자열 목록입니다.                                                                                                          | `List<String>`            |                             |
| `minP`                     |                                                                                                                                                                                   | `Double`                  |                             |
| `responseFormat`           | 생성된 출력을 위한 원하는 형식입니다. TEXT 또는 JSON(선택적 JSON 스키마 정의 포함)                                                                                    | `ResponseFormat`          |                             |
| `think`                    | [사고](https://ollama.com/blog/thinking)를 제어합니다.                                                                                                                            | `Boolean`                 |                             |
| `returnThinking`           |                                                                                                                                                                                   | `Boolean`                 |                             |
| `timeout`                  | API 호출이 완료되기까지 허용되는 최대 시간입니다.                                                                                                                            | `Duration`                | PT60S                       |
| `customHeaders`            | 사용자 지정 HTTP 헤더입니다.                                                                                                                                                              | `Map<String, String>`     |                             |
| `logRequests`              |                                                                                                                                                                                   | `Boolean`                 |                             |
| `logResponses`             |                                                                                                                                                                                   | `Boolean`                 |                             |
| `listeners`                | [채팅 모델 관측 가능성](https://docs.langchain4j.dev/tutorials/observability#chat-model-observability) 참조                                                                     | `List<ChatModelListener>` |                             |
| `supportedCapabilities`    | `AiServices` API에서 사용하는 모델 기능 세트 (`OllamaChatModel`만 지원)                                                                                             | `Set<Capability>`         | RESPONSE_FORMAT_JSON_SCHEMA |
| `maxRetries`               | API 호출 실패 시 최대 재시도 횟수입니다.                                                                                                                        | `Integer`                 |                             |

#### 사용 예제
```java
OllamaChatModel ollamaChatModel = OllamaChatModel.builder()
    .baseUrl("http://localhost:11434")
    .modelName("llama3.1")
    .temperature(0.8)
    .timeout(Duration.ofSeconds(60))
    .build();
```

#### Spring Boot와 함께 사용하는 예제
```properties
langchain4j.ollama.chat-model.base-url=http://localhost:11434
langchain4j.ollama.chat-model.model-name=llama3.1
langchain4j.ollama.chat-model.temperature=0.8
langchain4j.ollama.chat-model.timeout=PT60S
```

### JSON 모드

```java
OllamaChatModel ollamaChatModel = OllamaChatModel.builder()
    .baseUrl("http://localhost:11434")
    .modelName("llama3.1")
    .responseFormat(ResponseFormat.JSON)    
    .temperature(0.8)
    .timeout(Duration.ofSeconds(60))
    .build();
```

### 구조화된 출력

#### 빌더를 사용한 JSON 스키마 정의

```java
OllamaChatModel ollamaChatModel = OllamaChatModel.builder()
    .baseUrl("http://localhost:11434")
    .modelName("llama3.1")
    .responseFormat(ResponseFormat.builder()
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
    .temperature(0.8)
    .timeout(Duration.ofSeconds(60))
    .build();
```

#### ChatRequest API를 사용한 JSON 스키마

```java
OllamaChatModel ollamaChatModel = OllamaChatModel.builder()
    .baseUrl("http://localhost:11434")
    .modelName("llama3.1")
    .build();

ChatResponse chatResponse = ollamaChatModel.chat(ChatRequest.builder()
        .messages(userMessage("캐나다에 대해 말해주세요."))
        .responseFormat(ResponseFormat.builder()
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
        .build());

String jsonFormattedResponse = chatResponse.aiMessage().text();

/* jsonFormattedResponse value:

  {
    "capital" : "Ottawa",
    "languages" : [ "English", "French" ],
    "name" : "Canada"
  }

 */


```


### AiServices와 함께 사용하는 JSON 스키마

`OllamaChatModel`이 지원 기능 `RESPONSE_FORMAT_JSON_SCHEMA`로 생성되면 `AIService`가 인터페이스 반환 값에서 스키마를 자동으로 생성합니다. 자세한 내용은 [구조화된 출력](/tutorials/structured-outputs.md#using-json-schema-with-ai-services)을 참조하세요

```java
OllamaChatModel ollamaChatModel = OllamaChatModel.builder()
    .baseUrl("http://localhost:11434")
    .modelName("llama3.1")
    .supportedCapabilities(RESPONSE_FORMAT_JSON_SCHEMA)    
    .build();
```

### 사고 / 추론

[사고](https://ollama.com/blog/thinking) 기능이 지원되며 다음 매개변수로
제어됩니다:
- `think`: LLM이 사고하는지 여부와 방법을 제어합니다:
  - `true`: LLM이 사고하고 별도의 `thinking` 필드에 사고를 반환합니다
  - `false`: LLM이 사고하지 않습니다
  - `null` (설정되지 않음): 추론 LLM(예: DeepSeek R1)은 `<think>`와 `</think>`로 구분된 사고를 실제 응답 앞에 추가합니다
- `returnThinking`: API 응답의 `thinking` 필드가 파싱되고
`AiMessage.thinking()`에 반환되는지 여부와 `OllamaStreamingChatModel` 사용 시 `StreamingChatResponseHandler.onPartialThinking()`과
`TokenStream.onPartialThinking()` 콜백을 호출할지 여부를 제어합니다. 기본값은 비활성화입니다.

다음은 사고를 구성하는 방법의 예제입니다:
```java
ChatModel model = OllamaChatModel.builder()
        .baseUrl("http://localhost:11434")
        .modelName("qwen3:0.6b")
        .think(true)
        .returnThinking(true)
        .build();
```

### 사용자 지정 메시지

`OllamaChatModel`과 `OllamaStreamingChatModel`은 표준 채팅 메시지 유형 외에도 사용자 지정 채팅 메시지를 지원합니다.
사용자 지정 메시지는 임의의 속성을 가진 메시지를 지정하는 데 사용할 수 있습니다. 이는
검색 증강 생성(RAG)에 사용되는 검색된 컨텍스트를 평가하기 위해 비표준 메시지를 사용하는
[Granite Guardian](https://ollama.com/library/granite3-guardian)과 같은 일부 모델에 유용할 수 있습니다.

`CustomMessage`를 사용하여 임의의 속성을 가진 메시지를 지정하는 방법을 살펴보겠습니다:

```java
OllamaChatModel ollamaChatModel = OllamaChatModel.builder()
    .baseUrl("http://localhost:11434")
    .modelName("granite3-guardian")
    .build();
 
String retrievedContext = "조약 체결의 중요한 부분 중 하나는 조약에 서명한다는 것이 상대방이 주권 국가임을 인정하고 고려 중인 합의가 국제법에 따라 집행 가능하다는 것을 의미한다는 것입니다. 따라서 국가들은 합의를 조약이라고 부르는 데 매우 신중할 수 있습니다. 예를 들어, 미국 내에서는 주 간의 합의는 협약(compacts)이고, 주와 연방 정부 또는 정부 기관 간의 합의는 양해각서(memoranda of understanding)입니다.";

List<ChatMessage> messages = List.of(
    SystemMessage.from("context_relevance"),
    UserMessage.from("조약 체결의 역사는 무엇입니까?"),
    CustomMessage.from(Map.of(
        "role", "context",
        "content", retrievedContext
    ))
);

ChatResponse chatResponse = ollamaChatModel.chat(ChatRequest.builder().messages(messages).build());

System.out.println(chatResponse.aiMessage().text()); // "Yes" (Granite Guardian에 의해 위험이 감지되었음을 의미)
```

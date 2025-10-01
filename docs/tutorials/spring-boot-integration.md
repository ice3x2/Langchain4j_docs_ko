---
sidebar_position: 27
---

# Spring Boot 통합

LangChain4j는 다음을 위한 [Spring Boot 스타터](https://github.com/langchain4j/langchain4j-spring)를 제공합니다:
- 인기 있는 통합
- 선언적 [AI 서비스](/tutorials/ai-services)


## Spring Boot 스타터

Spring Boot 스타터는 프로퍼티를 통해
[언어 모델](/category/language-models),
[임베딩 모델](/category/embedding-models),
[임베딩 스토어](/category/embedding-stores),
그리고 기타 핵심 LangChain4j 컴포넌트를 생성하고 구성하는 데 도움을 줍니다.

[Spring Boot 스타터](https://github.com/langchain4j/langchain4j-spring) 중 하나를 사용하려면
해당 의존성을 가져오면 됩니다.

Spring Boot 스타터 의존성의 이름 규칙은 다음과 같습니다: `langchain4j-{integration-name}-spring-boot-starter`.

예를 들어, OpenAI (`langchain4j-open-ai`)의 경우 의존성 이름은 `langchain4j-open-ai-spring-boot-starter`가 됩니다:
```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-spring-boot-starter</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```

그런 다음 `application.properties` 파일에서 다음과 같이 모델 매개변수를 구성할 수 있습니다:
```
langchain4j.open-ai.chat-model.api-key=${OPENAI_API_KEY}
langchain4j.open-ai.chat-model.model-name=gpt-4o
langchain4j.open-ai.chat-model.log-requests=true
langchain4j.open-ai.chat-model.log-responses=true
...
```

이 경우, `OpenAiChatModel`(`ChatModel`의 구현체) 인스턴스가 자동으로 생성되며,
필요한 곳에서 자동 주입할 수 있습니다:
```java
@RestController
public class ChatController {

    ChatModel chatModel;

    public ChatController(ChatModel chatModel) {
        this.chatModel = chatModel;
    }

    @GetMapping("/chat")
    public String model(@RequestParam(value = "message", defaultValue = "안녕하세요") String message) {
        return chatModel.chat(message);
    }
}
```

`StreamingChatModel` 인스턴스가 필요한 경우,
`chat-model` 대신 `streaming-chat-model` 프로퍼티를 사용하세요:
```
langchain4j.open-ai.streaming-chat-model.api-key=${OPENAI_API_KEY}
...
```


## 선언적 AI 서비스를 위한 Spring Boot 스타터

LangChain4j는 [AI 서비스](/tutorials/ai-services), [RAG](/tutorials/rag), [도구](/tutorials/tools) 등을
자동 구성하기 위한 Spring Boot 스타터를 제공합니다.

통합 스타터 중 하나를 이미 가져왔다고 가정하고(위 참조),
`langchain4j-spring-boot-starter`를 가져옵니다:
```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-spring-boot-starter</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```

이제 AI 서비스 인터페이스를 정의하고 `@AiService`로 어노테이션할 수 있습니다:
```java
@AiService
interface Assistant {

    @SystemMessage("당신은 정중한 어시스턴트입니다")
    String chat(String userMessage);
}
```

AI 기능을 갖춘 표준 Spring Boot `@Service`로 생각하면 됩니다.

애플리케이션이 시작되면, LangChain4j 스타터는 클래스패스를 스캔하여
`@AiService`로 어노테이션된 모든 인터페이스를 찾습니다.
발견된 각 AI 서비스에 대해 애플리케이션 컨텍스트에서 사용 가능한 모든 LangChain4j 컴포넌트를 사용하여
이 인터페이스의 구현을 생성하고 빈으로 등록하므로,
필요한 곳에서 자동 주입할 수 있습니다:
```java
@RestController
class AssistantController {

    @Autowired
    Assistant assistant;

    @GetMapping("/chat")
    public String chat(String message) {
        return assistant.chat(message);
    }
}
```

### 자동 컴포넌트 연결
다음 컴포넌트들이 애플리케이션 컨텍스트에서 사용 가능한 경우 AI 서비스에 자동으로 연결됩니다:
- `ChatModel`
- `StreamingChatModel`
- `ChatMemory`
- `ChatMemoryProvider`
- `ContentRetriever`
- `RetrievalAugmentor`
- `@Tool`로 어노테이션된 모든 `@Component` 또는 `@Service` 클래스의 메서드
예시:
```java
@Component
public class BookingTools {

    private final BookingService bookingService;

    public BookingTools(BookingService bookingService) {
        this.bookingService = bookingService;
    }

    @Tool
    public Booking getBookingDetails(String bookingNumber, String customerName, String customerSurname) {
        return bookingService.getBookingDetails(bookingNumber, customerName, customerSurname);
    }

    @Tool
    public void cancelBooking(String bookingNumber, String customerName, String customerSurname) {
        bookingService.cancelBooking(bookingNumber, customerName, customerSurname);
    }
}
```

:::note
애플리케이션 컨텍스트에 동일한 유형의 여러 컴포넌트가 있는 경우, 애플리케이션이 시작되지 않습니다.
이 경우 명시적 연결 모드를 사용하세요(아래 설명 참조).
:::

### 명시적 컴포넌트 연결

여러 AI 서비스가 있고 각각에 다른 LangChain4j 컴포넌트를 연결하려는 경우,
명시적 연결 모드(`@AiService(wiringMode = EXPLICIT)`)를 사용하여 사용할 컴포넌트를 지정할 수 있습니다.

두 개의 `ChatModel`이 구성되어 있다고 가정해보겠습니다:
```properties
# OpenAI
langchain4j.open-ai.chat-model.api-key=${OPENAI_API_KEY}
langchain4j.open-ai.chat-model.model-name=gpt-4o-mini

# Ollama
langchain4j.ollama.chat-model.base-url=http://localhost:11434
langchain4j.ollama.chat-model.model-name=llama3.1
```

```java
@AiService(wiringMode = EXPLICIT, chatModel = "openAiChatModel")
interface OpenAiAssistant {

    @SystemMessage("당신은 정중한 어시스턴트입니다")
    String chat(String userMessage);
}

@AiService(wiringMode = EXPLICIT, chatModel = "ollamaChatModel")
interface OllamaAssistant {

    @SystemMessage("당신은 정중한 어시스턴트입니다")
    String chat(String userMessage);
}
```

:::note
이 경우 **모든** 컴포넌트를 명시적으로 지정해야 합니다.
:::

자세한 내용은 [여기](https://github.com/langchain4j/langchain4j-spring/blob/main/langchain4j-spring-boot-starter/src/main/java/dev/langchain4j/service/spring/AiService.java)에서 확인할 수 있습니다.

### AI 서비스 등록 이벤트 수신

선언적 방식으로 AI 서비스 개발을 완료한 후, `ApplicationListener<AiServiceRegisteredEvent>` 인터페이스를 구현하여
`AiServiceRegisteredEvent`를 수신할 수 있습니다.
이 이벤트는 AI 서비스가 Spring 컨텍스트에 등록될 때 발생하며,
런타임에 등록된 모든 AI 서비스와 해당 도구에 대한 정보를 얻을 수 있습니다.
다음은 예시입니다:
```java
@Component
class AiServiceRegisteredEventListener implements ApplicationListener<AiServiceRegisteredEvent> {


    @Override
    public void onApplicationEvent(AiServiceRegisteredEvent event) {
        Class<?> aiServiceClass = event.aiServiceClass();
        List<ToolSpecification> toolSpecifications = event.toolSpecifications();
        for (int i = 0; i < toolSpecifications.size(); i++) {
            System.out.printf("[%s]: [도구-%s]: %s%n", aiServiceClass.getSimpleName(), i + 1, toolSpecifications.get(i));
        }
    }
}
```

## Flux

스트리밍 시 AI 서비스의 반환 타입으로 `Flux<String>`을 사용할 수 있습니다:
```java
@AiService
interface Assistant {

    @SystemMessage("당신은 정중한 어시스턴트입니다")
    Flux<String> chat(String userMessage);
}
```
이를 위해서는 `langchain4j-reactor` 모듈을 가져와야 합니다.
자세한 내용은 [여기](/tutorials/ai-services#flux)를 참조하세요.


## 관찰 가능성

`ChatModel` 또는 `StreamingChatModel` 빈에 대한 관찰 가능성을 활성화하려면,
하나 이상의 `ChatModelListener` 빈을 선언해야 합니다:

```java
@Configuration
class MyConfiguration {

    @Bean
    ChatModelListener chatModelListener() {
        return new ChatModelListener() {

            private static final Logger log = LoggerFactory.getLogger(ChatModelListener.class);

            @Override
            public void onRequest(ChatModelRequestContext requestContext) {
                log.info("요청: {}", requestContext.chatRequest());
            }

            @Override
            public void onResponse(ChatModelResponseContext responseContext) {
                log.info("응답: {}", responseContext.chatResponse());
            }

            @Override
            public void onError(ChatModelErrorContext errorContext) {
                log.info("오류: {}", errorContext.error().getMessage());
            }
        };
    }
}
```

애플리케이션 컨텍스트의 모든 `ChatModelListener` 빈은
Spring Boot 스타터 중 하나에서 생성된 모든 `ChatModel` 및 `StreamingChatModel` 빈에
자동으로 주입됩니다.

## 테스팅

- [고객 지원 에이전트를 위한 통합 테스팅 예시](https://github.com/langchain4j/langchain4j-examples/blob/main/customer-support-agent-example/src/test/java/dev/langchain4j/example/CustomerSupportAgentIT.java)

## 지원 버전

LangChain4j Spring Boot 통합에는 Java 17과 Spring Boot 3.2가 필요합니다.

## 예시
- [ChatModel API](/tutorials/chat-and-language-models)를 사용한 [저수준 Spring Boot 예시](https://github.com/langchain4j/langchain4j-examples/blob/main/spring-boot-example/src/main/java/dev/langchain4j/example/lowlevel/ChatModelController.java)
- [AI 서비스](/tutorials/ai-services)를 사용한 [고수준 Spring Boot 예시](https://github.com/langchain4j/langchain4j-examples/blob/main/spring-boot-example/src/main/java/dev/langchain4j/example/aiservice/AssistantController.java)
- [Spring Boot를 사용한 고객 지원 에이전트 예시](https://github.com/langchain4j/langchain4j-examples/blob/main/customer-support-agent-example/src/main/java/dev/langchain4j/example/CustomerSupportAgentApplication.java)

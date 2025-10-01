---
sidebar_position: 35
---

# Payara Micro 통합

LangChain4j는 Jakarta EE와 MicroProfile의 표준 기능을 활용하여 의존성 주입과 구성을 위해 Payara Micro 애플리케이션에 원활하게 통합할 수 있습니다.

이 가이드는 MicroProfile Config로 구성을 관리하면서 LangChain4j 모델을 직접 인스턴스화하고 사용하는 JAX-RS 리소스를 만드는 방법을 보여줍니다.

## Maven 의존성

먼저 pom.xml 파일에 핵심 langchain4j 의존성과 필요한 특정 모델 통합 모듈을 추가합니다:
```xml
<properties>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
    <maven.compiler.release>21</maven.compiler.release>
    <jakartaee-api.version>10.0.0</jakartaee-api.version>
    <payara.version>6.2025.5</payara.version>
    <version.langchain4j>1.6.0</version.langchain4j>
</properties>

<dependencies>
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-open-ai</artifactId>
        <version>${version.langchain4j}</version>
    </dependency>

    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-google-ai-gemini</artifactId>
        <version>${version.langchain4j}</version>
    </dependency>

    <dependency>
        <groupId>jakarta.platform</groupId>
        <artifactId>jakarta.jakartaee-api</artifactId>
        <version>${jakartaee-api.version}</version>
        <scope>provided</scope>
    </dependency>
</dependencies>
```

## 여러 모델 구성

`src/main/resources/META-INF/microprofile-config.properties`에 위치한 MicroProfile 구성 파일에 각 모델의 속성을 제공하여 여러 AI 모델을 구성할 수 있습니다:
```
openai.api.key=${OPENAI_API_KEY}
openai.chat.model=gpt-4o-mini

google-ai-gemini.chat-model.api-key=${GEMINI_KEY}
google-ai-gemini.chat-model.model-name=gemini-2.0-flash-lite

deepseek.api.key=${DEEPSEEK_API_KEY}
deepseek.chat.model=deepseek-reasoner
```

## 채팅 리소스 구현

이 접근 방식에서 각 JAX-RS 리소스는 자체 AI 모델 인스턴스를 담당합니다. 이 패턴은 각 프로바이더에 대해 반복됩니다.

`RestConfiguration` 클래스는 `jakarta.ws.rs.core.Application`을 확장하고 모든 REST 엔드포인트의 기본 경로 `/api`를 정의합니다:

```java
import jakarta.ws.rs.ApplicationPath;
import jakarta.ws.rs.core.Application;

@ApplicationPath("api")
public class RestConfiguration extends Application {
}
```
각 모델에 대해 다음을 수행하는 JAX-RS 리소스 클래스가 있습니다:

- `@Inject`와 `@ConfigProperty`를 사용하여 구성 프로퍼티를 주입합니다.
- 프로퍼티가 주입된 후 모델 인스턴스를 구축하기 위해 `@PostConstruct` 어노테이션이 있는 메서드를 사용합니다.
- 모델과 상호작용하기 위한 `@GET` 엔드포인트를 생성합니다.

```java
@Path("openai")
public class OpenAiChatModelResource {

    @Inject
    @ConfigProperty(name = "openai.api.key")
    private String openAiApiKey;

    @Inject
    @ConfigProperty(name = "openai.chat.model")
    private String modelName;

    private OpenAiChatModel chatModel;

    @PostConstruct
    public void init() {
        chatModel = OpenAiChatModel.builder()
                .apiKey(openAiApiKey)
                .modelName(modelName)
                .build();
    }

    @GET
    @Path("chat")
    @Produces(MediaType.TEXT_PLAIN)
    public String chat(@QueryParam("message") @DefaultValue("안녕하세요") String message) {
        return chatModel.generate(message);
    }
}
```

`GeminiChatModelResource`와 `DeepSeekChatModelResource`에도 동일한 패턴이 사용됩니다.

마지막 리소스는 라이브러리의 유연성을 보여주며, baseUrl만 [deepseek API](https://api.deepseek.com)로 변경하여 `OpenAiChatModel` 클래스를 재사용합니다.

## API 문서화

예제 프로젝트는 API 엔드포인트를 대화식으로 탐색하고 테스트하기 위한 Swagger UI를 포함합니다.

webapp 폴더의 `index.html` 파일은 Payara Micro가 `/openapi` 엔드포인트에서 자동 생성하는 OpenAPI 사양을 로드하도록 Swagger UI를 구성합니다:
```json
openapi: 3.0.0
info:
  title: Deployed Resources
  version: 1.0.0
...

endpoints:
/:
- /api/deepseek/chat
- /api/gemini/chat
- /api/openai/chat
components: {}
```

## 예제 애플리케이션 실행

프로젝트는 Payara Micro Maven 플러그인으로 실행하도록 구성되어 있습니다.

### 전제 조건:
- Java SE 21+
- Maven 실행

### 실행
1. 프로젝트의 루트 디렉토리에서 터미널을 엽니다.
2. API 키에 대한 필수 환경 변수를 설정합니다. 애플리케이션은 AI 서비스로 인증하기 위해 이들이 필요합니다. 다음을 구성해야 합니다:
   - OPENAI_API_KEY
   - GEMINI_KEY
   - DEEPSEEK_API_KEY
3. 다음 Maven 명령을 실행합니다: `mvn clean package payara-micro:start`

서버가 시작된 후 두 가지 방법으로 엔드포인트를 테스트할 수 있습니다:

1. **IntelliJ IDEA** (Ultimate Edition) 또는 유사한 기능을 가진 **다른 IDE**를 사용하는 경우, `.http` 파일에서 직접 요청을 실행할 수 있습니다:

    a. `src/test/resources/`에 위치한 `test.http` 파일을 엽니다.

    b. IDE는 각 요청 정의 옆에 작은 녹색 "재생" 아이콘을 표시합니다:
    ![](/img/payara-micro-test-http.png)

    c. 실행하려는 요청 옆의 아이콘을 클릭합니다. API의 응답이 IDE의 도구 창에 직접 표시됩니다:
    ![](/img/payara-micro-test-results.png)

2. AI 채팅 인터페이스 사용

    브라우저에서 http://localhost:8080/로 이동합니다. 이렇게 하면 브라우저에서 직접 사용 가능한 엔드포인트를 탐색하고 테스트할 수 있는 대화형 **채팅 페이지**가 열립니다:
    ![](/img/payara-micro-ai-chat.png)

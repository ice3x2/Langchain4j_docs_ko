---
sidebar_position: 16
---

# OpenAI 공식 SDK

:::note

이 문서는 [공식 OpenAI Java SDK](https://github.com/openai/openai-java)를 사용하는 `OpenAI Official SDK` 통합에 대한 설명서입니다.

LangChain4j는 채팅 모델을 사용하기 위해 OpenAI와 4가지 다른 통합을 제공하며, 이것은 #2번입니다:

- [OpenAI](/integrations/language-models/open-ai)는 OpenAI REST API의 사용자 지정 Java 구현을 사용하며, Quarkus(Quarkus REST 클라이언트 사용) 및 Spring(Spring의 RestClient 사용)과 가장 잘 작동합니다.
- [OpenAI Official SDK](/integrations/language-models/open-ai-official)는 공식 OpenAI Java SDK를 사용합니다.
- [Azure OpenAI](/integrations/language-models/azure-open-ai)는 Microsoft의 Azure SDK를 사용하며, 고급 Azure 인증 메커니즘을 포함한 Microsoft Java 스택을 사용하는 경우 가장 잘 작동합니다.
- [GitHub Models](/integrations/language-models/github-models)는 Azure AI Inference API를 사용하여 GitHub Models에 접근합니다.

:::

## 이 통합의 사용 사례

이 통합은 [OpenAI Java SDK GitHub 리포지토리](https://github.com/openai/openai-java)를 사용하며, 다음에서 제공하는 모든 OpenAI 모델에 작동합니다:

- OpenAI
- Azure OpenAI
- GitHub Models

또한 DeepSeek과 같이 OpenAI API를 지원하는 모델과도 작동합니다.

## OpenAI 문서

- [OpenAI Java SDK GitHub 리포지토리](https://github.com/openai/openai-java)
- [OpenAI API 문서](https://platform.openai.com/docs/introduction)
- [OpenAI API 레퍼런스](https://platform.openai.com/docs/api-reference)

## Maven 의존성

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-official</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```

## Configuring the models

:::note
This configuration, as well as the next section about its usage, is for non-streaming mode (also known as "blocking" or "synchronous" mode).
Streaming mode is detailed 2 sections below: it allows for real-time chat with the model, but is more complex to use.
:::

To use OpenAI models, you usually need an endpoint URL, an API key, and a model name. This depends on where the model is hosted, and this integration tries
to make it easier with some auto-configuration:

### Generic configuration

```java
import com.openai.models.ChatModel;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.openaiofficial.OpenAiOfficialChatModel;

import static com.openai.models.ChatModel.GPT_5_MINI;

// ....

ChatModel model = OpenAiOfficialChatModel.builder()
        .baseUrl(System.getenv("OPENAI_BASE_URL"))
        .apiKey(System.getenv("OPENAI_API_KEY"))
        .modelName(GPT_5_MINI)
        .build();
```

### OpenAI 구성

OpenAI `baseUrl` (`https://api.openai.com/v1`)은 기본값이므로 생략할 수 있습니다:

```java
ChatModel model = OpenAiOfficialChatModel.builder()
        .apiKey(System.getenv("OPENAI_API_KEY"))
        .modelName(GPT_5_MINI)
        .build();
```

### Azure OpenAI 구성

#### 일반 구성

Azure OpenAI의 경우 `baseUrl` 설정이 필수이며, URL이 `openai.azure.com`으로 끝나면 Azure OpenAI가 자동으로 감지됩니다:

```java
ChatModel model = OpenAiOfficialChatModel.builder()
        .baseUrl(System.getenv("AZURE_OPENAI_ENDPOINT"))
        .apiKey(System.getenv("AZURE_OPENAI_KEY"))
        .modelName(GPT_5_MINI)
        .build();
```

Azure OpenAI 사용을 강제하려면 `isAzure()` 메서드를 사용할 수도 있습니다:

```java
ChatModel model = OpenAiOfficialChatModel.builder()
        .baseUrl(System.getenv("AZURE_OPENAI_ENDPOINT"))
        .apiKey(System.getenv("AZURE_OPENAI_KEY"))
        .isAzure(true)
        .modelName(GPT_5_MINI)
        .build();
```

#### 암호 없는 인증

API 키를 관리할 필요가 없어 더 안전한 "암호 없는" 인증을 사용하여 Azure OpenAI에 인증할 수 있습니다.

이를 위해 먼저 Azure OpenAI 인스턴스가 관리 ID를 지원하도록 구성한 다음, 이 애플리케이션에 액세스 권한을 부여해야 합니다. 예를 들어:

```bash
# Azure OpenAI 인스턴스에서 시스템 관리 ID 활성화
az cognitiveservices account identity assign \
    --name <your-openai-instance-name> \
    --resource-group <your-resource-group>

# 로그인한 ID 가져오기
az ad signed-in-user show \
    --query id -o tsv
    
# Azure OpenAI 인스턴스에 액세스 권한 부여
az role assignment create \
    --role "Cognitive Services OpenAI User" \
    --assignee <your-logged-identity-from-the-previous-command> \
    --scope "/subscriptions/<your-subscription-id>/resourceGroups/<your-resource-group>"
```

그런 다음 Maven `pom.xml`에 `azure-identity` 의존성을 추가해야 합니다:

```xml
<dependency>
    <groupId>com.azure</groupId>
    <artifactId>azure-identity</artifactId>
</dependency>
```

API 키가 구성되지 않은 경우 LangChain4j는 Azure OpenAI와 함께 자동으로 암호 없는 인증을 사용합니다.

### GitHub Models 구성

GitHub Models의 경우 기본 `baseUrl` (`https://models.inference.ai.azure.com`)을 사용할 수 있습니다:

```java
ChatModel model = OpenAiOfficialChatModel.builder()
        .baseUrl("https://models.inference.ai.azure.com")
        .apiKey(System.getenv("GITHUB_TOKEN"))
        .modelName(GPT_5_MINI)
        .build();
```

또는 `isGitHubModels()` 메서드를 사용하여 GitHub Models 사용을 강제할 수 있으며, 이는 자동으로 `baseUrl`을 설정합니다:

```java
ChatModel model = OpenAiOfficialChatModel.builder()
        .apiKey(System.getenv("GITHUB_TOKEN"))
        .modelName(GPT_5_MINI)
        .isGitHubModels(true)
        .build();
```

GitHub Models는 일반적으로 GitHub Actions 또는 GitHub Codespaces를 사용할 때 자동으로 채워지는 `GITHUB_TOKEN` 환경 변수를 사용하여 구성되므로 자동으로 감지됩니다:

```java
ChatModel model = OpenAiOfficialChatModel.builder()
        .modelName(GPT_5_MINI)
        .isGitHubModels(true)
        .build();
```

이 마지막 구성은 사용하기 쉽고, `GITHUB_TOKEN` 환경 변수가 코드나 GitHub 로그에 노출되지 않아 더 안전합니다.

## 모델 사용하기

이전 섹션에서 `ChatModel` 인터페이스를 구현하는 `OpenAiOfficialChatModel` 객체가 생성되었습니다.

이는 [AI 서비스](https://docs.langchain4j.dev/tutorials/spring-boot-integration/#langchain4j-spring-boot-starter)에서 사용하거나 Java 애플리케이션에서 직접 사용할 수 있습니다.

이 예제에서는 Spring Bean으로 자동 주입됩니다:

```java
@RestController
class ChatModelController {

    ChatModel chatModel;

    ChatModelController(ChatModel chatModel) {
        this.chatModel = chatModel;
    }

    @GetMapping("/model")
    public String model(@RequestParam(value = "message", defaultValue = "안녕하세요") String message) {
        return chatModel.chat(message);
    }
}
```

## 구조화된 출력
[구조화된 출력](https://openai.com/index/introducing-structured-outputs-in-the-api/) 기능은
[도구](/tutorials/tools)와 [응답 형식](/tutorials/ai-services#json-mode) 모두를 지원합니다.

구조화된 출력에 대한 자세한 정보는 [여기](/tutorials/structured-outputs)를 참조하세요.

### 도구를 위한 구조화된 출력
도구에 대한 구조화된 출력 기능을 활성화하려면 모델을 빌드할 때 `.strictTools(true)`를 설정하세요:

```java
OpenAiOfficialChatModel.builder()
        // ...
        .strictTools(true)
        .build();
```

이렇게 하면 모든 도구 매개변수가 자동으로 필수(JSON 스키마에서 `required`)가 되고
JSON 스키마의 각 `object`에 대해 `additionalProperties=false`가 설정됩니다. 이는 현재 OpenAI의 제한 사항 때문입니다.

### 응답 형식을 위한 구조화된 출력
AI 서비스 사용 시 응답 형식화를 위한 구조화된 출력 기능을 활성화하려면
모델을 빌드할 때 `supportedCapabilities(Set.of(RESPONSE_FORMAT_JSON_SCHEMA))`와 `.strictJsonSchema(true)`를 설정하세요:

```java
import static dev.langchain4j.model.chat.Capability.RESPONSE_FORMAT_JSON_SCHEMA;

// ...

OpenAiChatModel.builder()
        // ...
        .supportedCapabilities(Set.of(RESPONSE_FORMAT_JSON_SCHEMA))
        .strictJsonSchema(true)
        .build();
```

이 경우 AI 서비스는 주어진 POJO로부터 JSON 스키마를 자동으로 생성하고 LLM에 전달합니다.

## 스트리밍을 위한 모델 구성

:::note
위의 두 섹션에서는 비스트리밍 모드("블로킹" 또는 "동기" 모드라고도 함)에 대한 모델 구성 방법을 자세히 설명했습니다.
이 섹션은 모델과의 실시간 채팅을 허용하지만 사용하기가 더 복잡한 스트리밍 모드에 대한 것입니다.
:::

이것은 비스트리밍 모드와 유사하지만 `OpenAiOfficialChatModel` 대신 `OpenAiOfficialStreamingChatModel` 클래스를 사용해야 합니다:

```java
StreamingChatModel model = OpenAiOfficialStreamingChatModel.builder()
        .baseUrl(System.getenv("OPENAI_BASE_URL"))
        .apiKey(System.getenv("OPENAI_API_KEY"))
        .modelName(GPT_5_MINI)
        .build();
```

비스트리밍 구성 섹션에서 자세히 설명한 대로 Azure OpenAI 또는 GitHub Models 사용을 강제하기 위해 `isAzure()` 및 `isGitHubModels()` 메서드를 사용할 수도 있습니다.


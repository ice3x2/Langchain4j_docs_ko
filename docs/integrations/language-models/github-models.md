---
sidebar_position: 6
---

# GitHub Models

:::note

이는 Azure AI Inference API를 사용하여 GitHub Models에 접근하는 `GitHub Models` 통합에 대한 문서입니다.

LangChain4j는 채팅 모델 사용을 위해 OpenAI와 4가지 다른 통합을 제공하며, 이것은 4번째입니다:

- [OpenAI](/integrations/language-models/open-ai)는 OpenAI REST API의 사용자 정의 Java 구현을 사용하며, Quarkus(Quarkus REST 클라이언트 사용) 및 Spring(Spring의 RestClient 사용)에서 가장 잘 작동합니다.
- [OpenAI Official SDK](/integrations/language-models/open-ai-official)는 공식 OpenAI Java SDK를 사용합니다.
- [Azure OpenAI](/integrations/language-models/azure-open-ai)는 Microsoft의 Azure SDK를 사용하며, 고급 Azure 인증 메커니즘을 포함하여 Microsoft Java 스택을 사용하는 경우 가장 잘 작동합니다.
- [GitHub Models](/integrations/language-models/github-models)는 Azure AI Inference API를 사용하여 GitHub Models에 접근합니다.

:::

생성형 AI 애플리케이션을 개발하려는 경우, GitHub Models를 사용하여 AI 모델을 무료로 찾고 실험할 수 있습니다.
애플리케이션을 프로덕션에 배포할 준비가 되면 유료 Azure 계정의 토큰으로 전환할 수 있습니다.

## GitHub Models 문서

- [GitHub Models 문서](https://docs.github.com/en/github-models)
- [GitHub Models 마켓플레이스](https://github.com/marketplace/models)

## Maven 의존성

### 일반 Java

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-github-models</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```

## GitHub 토큰

GitHub Models를 사용하려면 인증을 위한 GitHub 토큰이 필요합니다.

토큰은 [GitHub 개발자 설정 > 개인 액세스 토큰](https://github.com/settings/tokens)에서 생성하고 관리합니다.

토큰을 받으면 환경 변수로 설정하여 코드에서 사용할 수 있습니다:

```bash
export GITHUB_TOKEN="<여기에-GitHub-토큰-입력>"
```

## GitHub 토큰으로 `GitHubModelsChatModel` 생성하기

### 일반 Java

```java
GitHubModelsChatModel model = GitHubModelsChatModel.builder()
        .gitHubToken(System.getenv("GITHUB_TOKEN"))
        .modelName("gpt-4o-mini")
        .build();
```

이렇게 하면 `GitHubModelsChatModel`의 인스턴스가 생성됩니다.
모델 매개변수(예: `temperature`)는 `GitHubModelsChatModel`의 빌더에서 값을 제공하여 사용자 지정할 수 있습니다.

### Spring Boot

`GitHubModelsChatModelConfiguration` Spring Bean을 생성합니다:

```Java
package com.example.demo.configuration.github;

import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.github.GitHubModelsChatModel;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.Profile;

@Configuration
@Profile("github")
public class GitHubModelsChatModelConfiguration {

    @Value("${GITHUB_TOKEN}")
    private String gitHubToken;

    @Bean
    ChatModel gitHubModelsChatModel() {
        return GitHubModelsChatModel.builder()
                .gitHubToken(gitHubToken)
                .modelName("gpt-4o-mini")
                .logRequestsAndResponses(true)
                .build();
    }
}
```

이 구성은 `GitHubModelsChatModel` 빈을 생성하며,
[AI 서비스](https://docs.langchain4j.dev/tutorials/spring-boot-integration/#langchain4j-spring-boot-starter)에서 사용하거나
필요한 곳에 autowire할 수 있습니다. 예를 들어:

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

## GitHub 토큰으로 `GitHubModelsStreamingChatModel` 생성하기

### 일반 Java

```java
GitHubModelsStreamingChatModel model = GitHubModelsStreamingChatModel.builder()
        .gitHubToken(System.getenv("GITHUB_TOKEN"))
        .modelName("gpt-4o-mini")
        .logRequestsAndResponses(true)
        .build();
```

### Spring Boot

`GitHubModelsStreamingChatModelConfiguration` Spring Bean을 생성합니다:
```Java
package com.example.demo.configuration.github;

import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.github.GitHubModelsChatModel;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.Profile;

@Configuration
@Profile("github")
public class GitHubModelsStreamingChatModelConfiguration {

    @Value("${GITHUB_TOKEN}")
    private String gitHubToken;

    @Bean
    GitHubModelsStreamingChatModel gitHubModelsStreamingChatModel() {
        return GitHubModelsStreamingChatModel.builder()
                .gitHubToken(System.getenv("GITHUB_TOKEN"))
                .modelName("gpt-4o-mini")
                .logRequestsAndResponses(true)
                .build();
    }
}
```

## 예제

- [GitHub Models 예제](https://github.com/langchain4j/langchain4j-examples/tree/main/github-models-examples/src/main/java)

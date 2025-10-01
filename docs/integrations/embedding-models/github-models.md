---
sidebar_position: 6
---

# GitHub Models

:::note

이것은 GitHub Models에 액세스하기 위해 Azure AI Inference API를 사용하는 `GitHub Models` 통합에 대한 문서입니다.

LangChain4j는 임베딩 모델 사용을 위해 OpenAI와 4가지 다른 통합을 제공하며, 이것은 #4입니다:

- [OpenAI](/integrations/language-models/open-ai)는 OpenAI REST API의 커스텀 Java 구현을 사용하며, Quarkus(Quarkus REST 클라이언트 사용) 및 Spring(Spring의 RestClient 사용)에서 가장 잘 작동합니다.
- [OpenAI Official SDK](/integrations/language-models/open-ai-official)는 공식 OpenAI Java SDK를 사용합니다.
- [Azure OpenAI](/integrations/language-models/azure-open-ai)는 Microsoft의 Azure SDK를 사용하며, Microsoft Java 스택을 사용하는 경우(고급 Azure 인증 메커니즘 포함) 가장 잘 작동합니다.
- [GitHub Models](/integrations/language-models/github-models)는 GitHub Models에 액세스하기 위해 Azure AI Inference API를 사용합니다.

:::

생성형 AI 애플리케이션을 개발하려면, GitHub Models를 사용하여 무료로 AI 모델을 찾고 실험할 수 있습니다.
애플리케이션을 프로덕션으로 전환할 준비가 되면, 유료 Azure 계정의 토큰으로 전환할 수 있습니다.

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

토큰이 있으면, 환경 변수로 설정하고 코드에서 사용할 수 있습니다:

```bash
export GITHUB_TOKEN="<여기에-github-토큰-입력>"
```

## GitHub 토큰으로 `GitHubModelsEmbeddingModel` 생성하기

```java
GitHubModelsEmbeddingModel model = GitHubModelsEmbeddingModel.builder()
        .gitHubToken(System.getenv("GITHUB_TOKEN"))
        .modelName(TEXT_EMBEDDING_3_SMALL)
        .logRequestsAndResponses(true)
        .build();
```

이렇게 하면 `GitHubModelsEmbeddingModel`의 인스턴스가 생성됩니다.

## 모델 사용하기

```java
Response<Embedding> response = model.embed("이 문장을 임베딩해주세요.");
```

## 예제

- [GitHub Models 예제](https://github.com/langchain4j/langchain4j-examples/tree/main/github-models-examples/src/main/java)

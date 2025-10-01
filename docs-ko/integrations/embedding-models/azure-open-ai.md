---
sidebar_position: 3
---

# Azure OpenAI

:::note

이것은 Microsoft의 Azure SDK를 사용하는 `Azure OpenAI` 통합을 위한 문서이며, Microsoft Java 스택을 사용하는 경우(고급 Azure 인증 메커니즘 포함) 가장 잘 작동합니다.

LangChain4j는 임베딩 모델 사용을 위해 OpenAI와 4가지 다른 통합을 제공하며, 이것은 #3입니다:

- [OpenAI](/integrations/language-models/open-ai)는 OpenAI REST API의 커스텀 Java 구현을 사용하며, Quarkus(Quarkus REST 클라이언트 사용) 및 Spring(Spring의 RestClient 사용)에서 가장 잘 작동합니다.
- [OpenAI Official SDK](/integrations/language-models/open-ai-official)는 공식 OpenAI Java SDK를 사용합니다.
- [Azure OpenAI](/integrations/language-models/azure-open-ai)는 Microsoft의 Azure SDK를 사용하며, Microsoft Java 스택을 사용하는 경우(고급 Azure 인증 메커니즘 포함) 가장 잘 작동합니다.
- [GitHub Models](/integrations/language-models/github-models)는 GitHub Models에 액세스하기 위해 Azure AI Inference API를 사용합니다.

:::

Azure OpenAI는 텍스트나 이미지를 차원 벡터 공간으로 변환할 수 있는 몇 가지 임베딩 모델(`text-embedding-3-small`, `text-embedding-ada-002` 등)을 제공합니다.

## Maven 의존성

### 일반 Java
```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-azure-open-ai</artifactId>
    <version>1.6.0</version>
</dependency>
```

### Spring Boot
```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-azure-open-ai-spring-boot-starter</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```


## `AzureOpenAiEmbeddingModel` 생성하기

### 일반 Java
```java
EmbeddingModel model = AzureOpenAiEmbeddingModel.builder()
        .apiKey(System.getenv("AZURE_OPENAI_KEY"))
        .deploymentName("text-embedding-3-small")
        .endpoint("https://langchain4j.openai.azure.com/")
        ...
        .build();
```

### Spring Boot
`application.properties`에 추가:
```properties
langchain4j.azure-open-ai.embedding-model.endpoint=https://langchain4j.openai.azure.com/
langchain4j.azure-open-ai.embedding-model.service-version=...
langchain4j.azure-open-ai.embedding-model.api-key=${AZURE_OPENAI_KEY}
langchain4j.azure-open-ai.embedding-model.deployment-name=text-embedding-3-small
langchain4j.azure-open-ai.embedding-model.timeout=...
langchain4j.azure-open-ai.embedding-model.max-retries=...
langchain4j.azure-open-ai.embedding-model.log-requests-and-responses=...
langchain4j.azure-open-ai.embedding-model.user-agent-suffix=...
langchain4j.azure-open-ai.embedding-model.dimensions=...
langchain4j.azure-open-ai.embedding-model.customHeaders=...
```


## 예제

- [AzureOpenAiEmbeddingModelExamples](https://github.com/langchain4j/langchain4j-examples/blob/main/azure-open-ai-examples/src/main/java/AzureOpenAiEmbeddingModelExamples.java)

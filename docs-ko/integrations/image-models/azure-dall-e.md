---
sidebar_position: 1
---

# Azure OpenAI Dall·E

:::note

이것은 Microsoft의 Azure SDK를 사용하는 `Azure OpenAI` 통합에 대한 문서로, 고급 Azure 인증 메커니즘을 포함한 Microsoft Java 스택을 사용하는 경우에 가장 적합합니다.

LangChain4j는 이미지 생성을 위해 OpenAI와 3가지 다른 통합을 제공하며, 이것은 #3입니다:

- [OpenAI](/integrations/language-models/open-ai)는 OpenAI REST API의 사용자 정의 Java 구현을 사용하며, Quarkus(Quarkus REST 클라이언트 사용) 및 Spring(Spring의 RestClient 사용)에서 가장 잘 작동합니다.

- [OpenAI Official SDK](/integrations/language-models/open-ai-official)는 공식 OpenAI Java SDK를 사용합니다.
- [Azure OpenAI](/integrations/language-models/azure-open-ai)는 Microsoft의 Azure SDK를 사용하며, 고급 Azure 인증 메커니즘을 포함한 Microsoft Java 스택을 사용하는 경우에 가장 적합합니다.

:::

Azure OpenAI는 다양한 이미지 처리 작업에 사용할 수 있는 몇 가지 이미지 모델(`dall-e-3` 등)을 제공합니다.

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


## `AzureOpenAiImageModel` 생성하기

### 일반 Java
```java
ImageModel model = AzureOpenAiImageModel.builder()
        .apiKey(System.getenv("AZURE_OPENAI_KEY"))
        .deploymentName("dall-e-3")
        .endpoint("https://langchain4j.openai.azure.com/")
        ...
        .build();
```

### Spring Boot
`application.properties`에 추가:
```properties
langchain4j.azure-open-ai.image-model.endpoint=https://langchain4j.openai.azure.com/
langchain4j.azure-open-ai.image-model.service-version=...
langchain4j.azure-open-ai.image-model.api-key=${AZURE_OPENAI_KEY}
langchain4j.azure-open-ai.image-model.deployment-name=dall-e-3
langchain4j.azure-open-ai.image-model.quality=...
langchain4j.azure-open-ai.image-model.size=...
langchain4j.azure-open-ai.image-model.user=...
langchain4j.azure-open-ai.image-model.style=...
langchain4j.azure-open-ai.image-model.response-format=...
langchain4j.azure-open-ai.image-model.timeout=...
langchain4j.azure-open-ai.image-model.max-retries=...
langchain4j.azure-open-ai.image-model.log-requests-and-responses=...
langchain4j.azure-open-ai.image-model.user-agent-suffix=...
langchain4j.azure-open-ai.image-model.customHeaders=...
```


## 예제

- [AzureOpenAIDallEExample](https://github.com/langchain4j/langchain4j-examples/blob/main/azure-open-ai-examples/src/main/java/AzureOpenAIDallEExample.java)

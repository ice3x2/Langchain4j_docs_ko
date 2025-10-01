---
sidebar_position: 16
---

# OpenAI Official SDK

:::note

이 문서는 [공식 OpenAI Java SDK](https://github.com/openai/openai-java)를 사용하는 `OpenAI Official SDK` 통합에 대한 문서입니다.

LangChain4j는 임베딩 모델 사용을 위해 OpenAI와 4가지 다른 통합을 제공하며, 이것은 #2입니다:

- [OpenAI](/integrations/language-models/open-ai)는 OpenAI REST API의 커스텀 Java 구현을 사용하며, Quarkus(Quarkus REST 클라이언트 사용) 및 Spring(Spring의 RestClient 사용)에서 가장 잘 작동합니다.
- [OpenAI Official SDK](/integrations/language-models/open-ai-official)는 공식 OpenAI Java SDK를 사용합니다.
- [Azure OpenAI](/integrations/language-models/azure-open-ai)는 Microsoft의 Azure SDK를 사용하며, 고급 Azure 인증 메커니즘을 포함한 Microsoft Java 스택을 사용하는 경우 가장 잘 작동합니다.
- [GitHub Models](/integrations/language-models/github-models)는 Azure AI Inference API를 사용하여 GitHub Models에 접근합니다.

:::

## 이 통합의 사용 사례

이 통합은 [OpenAI Java SDK GitHub 리포지토리](https://github.com/openai/openai-java)를 사용하며, 다음에서 제공하는 모든 OpenAI 모델에서 작동합니다:

- OpenAI
- Azure OpenAI
- GitHub Models

또한 OpenAI API를 지원하는 모델에서도 작동합니다.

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

## 모델 구성

OpenAI 모델을 사용하려면 일반적으로 엔드포인트 URL, API 키 및 모델 이름이 필요합니다. 이는 모델이 호스팅되는 위치에 따라 달라지며, 이 통합은 일부 자동 구성으로 이를 더 쉽게 만들려고 합니다:

### 일반 구성

```java
import com.openai.models.embeddings.EmbeddingModel;
import dev.langchain4j.model.embedding.EmbeddingModel;
import dev.langchain4j.model.openaiofficial.OpenAiOfficialEmbeddingModel;

import static com.openai.models.embeddings.EmbeddingModel.TEXT_EMBEDDING_3_SMALL;

// ....

EmbeddingModel model = OpenAiOfficialEmbeddingModel.builder()
        .baseUrl(System.getenv("AZURE_OPENAI_ENDPOINT"))
        .apiKey(System.getenv("AZURE_OPENAI_KEY"))
        .modelName(TEXT_EMBEDDING_3_SMALL)
        .build();
```

### Azure OpenAI 및 GitHub Models에 대한 특정 구성

[OpenAI Official Chat Model](/integrations/language-models/open-ai-official) 구성과 유사하게, `isAzure()` 및 `isGitHubModels()` 메서드를 사용하여 Azure OpenAI 및 GitHub Models로 `OpenAiOfficialEmbeddingModel`을 구성할 수 있습니다.

#### Azure OpenAI

```java
EmbeddingModel model = OpenAiOfficialEmbeddingModel.builder()
        .baseUrl(System.getenv("AZURE_OPENAI_ENDPOINT"))
        .apiKey(System.getenv("AZURE_OPENAI_KEY"))
        .modelName(TEXT_EMBEDDING_3_SMALL)
        .isAzure(true) // 기본 URL이 `openai.azure.com`으로 끝나는 경우 필요 없음
        .build();
```

[OpenAI Official Chat Model](/integrations/language-models/open-ai-official) 문서에 설명된 대로 "비밀번호 없는" 인증을 사용할 수도 있습니다.

#### GitHub Models

```java
EmbeddingModel model = OpenAiOfficialEmbeddingModel.builder()
        .modelName(TEXT_EMBEDDING_3_SMALL)
        .isGitHubModels(true)
        .build();
```

## 모델 사용

모델이 구성되면 임베딩을 생성하는 데 사용할 수 있습니다:

```java
Response<Embedding> response = model.embed("이 문장을 임베딩해 주세요.");
```

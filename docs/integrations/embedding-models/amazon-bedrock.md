---
sidebar_position: 2
---

# Amazon Bedrock


## Maven 의존성

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-bedrock</artifactId>
    <version>1.6.0</version>
</dependency>
```


## AWS 자격 증명
Amazon Bedrock 임베딩을 사용하려면 AWS 자격 증명을 구성해야 합니다.
옵션 중 하나는 `AWS_ACCESS_KEY_ID`와 `AWS_SECRET_ACCESS_KEY` 환경 변수를 설정하는 것입니다.
자세한 정보는 [여기](https://docs.aws.amazon.com/bedrock/latest/userguide/security-iam.html)에서 찾을 수 있습니다.

## Cohere 모델
- `BedrockCohereEmbeddingModel`

## Cohere 임베딩 모델
Bedrock Cohere 임베딩 모델에 대한 지원이 제공되며, 다음 버전을 사용할 수 있습니다:

- **`cohere.embed-english-v3`**
- **`cohere.embed-multilingual-v3`**

이 모델들은 영어 및 다국어 텍스트 처리 작업을 위한 고품질 텍스트 임베딩을 생성하는 데 이상적입니다.

### 구현 예제

다음은 Bedrock 임베딩 모델을 구성하고 사용하는 방법의 예제입니다:

```
BedrockCohereEmbeddingModel embeddingModel = BedrockCohereEmbeddingModel
        .builder()
        .region(Region.US_EAST_1)
        .model("cohere.embed-multilingual-v3")
        .inputType(BedrockCohereEmbeddingModel.InputType.SEARCH_QUERY)
        .truncation(BedrockCohereEmbeddingModel.Truncate.NONE)
        .build();
```

## API

- `BedrockTitanEmbeddingModel`
- `BedrockCohereEmbeddingModel`

## 예제

- [BedrockEmbeddingIT](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-bedrock/src/test/java/dev/langchain4j/model/bedrock/BedrockEmbeddingIT.java)

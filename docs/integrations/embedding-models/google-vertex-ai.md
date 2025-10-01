---
sidebar_position: 7
---

# Google Vertex AI

## 시작하기

시작하려면 [Vertex AI Gemini 통합 튜토리얼](../language-models/google-vertex-ai-gemini)의 `시작하기` 섹션에 설명된 단계를 따라
Google Cloud Platform 계정을 생성하고 Vertex AI API에 액세스할 수 있는 새 프로젝트를 설정하세요.

## 의존성 추가

프로젝트의 `pom.xml`에 다음 의존성을 추가하세요:

```xml
<dependency>
  <groupId>dev.langchain4j</groupId>
  <artifactId>langchain4j-vertex-ai</artifactId>
  <version>1.6.0-beta12</version>
</dependency>
```

또는 프로젝트의 `build.gradle`에:

```groovy
implementation 'dev.langchain4j:langchain4j-vertex-ai:1.6.0-beta12'
```

### 예제 코드 실행해보기:

[Vertex AI 임베딩 모델 사용 예제](https://github.com/langchain4j/langchain4j-examples/blob/main/other-examples/src/main/java/embedding/model/VertexAiEmbeddingModelExample.java)

`PROJECT_ID` 필드는 새 Google Cloud 프로젝트를 생성할 때 설정한 변수를 나타냅니다.

```java
import dev.langchain4j.data.embedding.Embedding;
import dev.langchain4j.model.embedding.EmbeddingModel;
import dev.langchain4j.model.output.Response;
import dev.langchain4j.model.vertexai.VertexAiEmbeddingModel;

public class VertexAiEmbeddingModelExample {
    
    private static final String PROJECT_ID = "YOUR-PROJECT-ID";
    private static final String MODEL_NAME = "textembedding-gecko@latest";

    public static void main(String[] args) {

        EmbeddingModel embeddingModel = VertexAiEmbeddingModel.builder()
                .project(PROJECT_ID)
                .location("us-central1")
                .endpoint("us-central1-aiplatform.googleapis.com:443")
                .publisher("google")
                .modelName(MODEL_NAME)
                .build();

        Response<Embedding> response = embeddingModel.embed("안녕하세요, 어떻게 지내세요?");
        
        Embedding embedding = response.content();

        int dimension = embedding.dimension(); // 768
        float[] vector = embedding.vector(); // [-0.06050122, -0.046411075, ...

        System.out.println(dimension);
        System.out.println(embedding.vectorAsList());
    }
}
```

### 사용 가능한 임베딩 모델

|영어 모델|다국어 모델|
|---|---|
|`textembedding-gecko@001`|`textembedding-gecko-multilingual@001`|
|`textembedding-gecko@003`|`text-multilingual-embedding-002`|
|`text-embedding-004`|   |

[다국어 모델 지원 언어 목록](https://cloud.google.com/vertex-ai/generative-ai/docs/embeddings/get-text-embeddings#language_coverage_for_textembedding-gecko-multilingual_models)

`@latest` 접미사가 붙은 모델 이름은 해당 모델의 최신 버전을 참조합니다.

기본적으로 대부분의 임베딩 모델은 768차원 벡터 임베딩을 출력합니다(구성 가능한 낮은 차원을 수용하는 "Matryoshka" 모델 제외).
API는 임베딩할 세그먼트당 최대 2,048개의 입력 토큰을 허용합니다.
최대 250개의 텍스트 세그먼트를 전송할 수 있습니다.
`VertexAiEmbeddingModel` 클래스는 동시에 250개 이상의 세그먼트를 임베딩하도록 요청할 때 자동으로 투명하게 요청을 배치로 분할합니다.
임베딩 API는 호출당(모든 세그먼트에 걸쳐) 총 20,000개 토큰으로 제한됩니다. 이 제한에 도달하면 `VertexAiEmbeddingModel`이 다시 요청을 배치 처리하여 해당 제한에 도달하지 않도록 합니다.

### 임베딩 모델 구성하기

```java
EmbeddingModel embeddingModel = VertexAiEmbeddingModel.builder()
    .project(PROJECT_ID)
    .location("us-central1")
    .endpoint("us-central1-aiplatform.googleapis.com:443") // optional
    .publisher("google")
    .modelName(MODEL_NAME)
    .maxRetries(2)             // 기본값 2
    .maxSegmentsPerBatch(250)  // 배치당 최대 250개 세그먼트
    .maxTokensPerBatch(2048)   // 세그먼트당 최대 2048개 토큰
    .taskType()                // 아래에서 다양한 작업 유형 참조
    .titleMetadataKey()        // RETRIEVAL_DOCUMENT 작업의 경우, 텍스트 세그먼트의
                               // 문서 출처를 식별하기 위한 제목을 지정할 수 있습니다
    .autoTruncate(false)       // 기본값 false: 2,048개 입력 토큰보다 긴 세그먼트를 자릅니다
    .outputDimensionality(512) // 다양한 출력 벡터 차원을 지원하는 모델용
    .credentials(credentials)  // 커스텀 Google Cloud 자격 증명    
    .build();
```

## 임베딩 작업 유형

임베딩 모델은 다양한 사용 사례에 사용할 수 있습니다.
더 나은 임베딩 값을 얻으려면 다음 중 하나의 _작업_을 지정할 수 있습니다:

* `RETRIEVAL_QUERY`
* `RETRIEVAL_DOCUMENT`
* `SEMANTIC_SIMILARITY`
* `CLASSIFICATION`
* `CLUSTERING`
* `QUESTION_ANSWERING`
* `FACT_VERIFICATION`
* `CODE_RETRIEVAL_QUERY`

[지원되는 모델](https://cloud.google.com/vertex-ai/generative-ai/docs/embeddings/task-types) 목록을 참조하세요.

### 참고자료

[Vertex AI 임베딩 모델에 대한 Google Codelab](https://codelabs.developers.google.com/codelabs/genai-chat-java-palm-langchain4j)

[사용 가능한 안정적인 임베딩 모델](https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/text-embeddings#model_versions)

[최신 임베딩 모델 버전](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versioning#palm-latest-models)

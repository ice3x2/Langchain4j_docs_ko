---
sidebar_position: 12
---

# Mistral AI
[Mistral AI 문서](https://docs.mistral.ai/)

### 프로젝트 설정

프로젝트에 langchain4j를 설치하려면 다음 의존성을 추가하세요:

Maven 프로젝트의 경우 `pom.xml`

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j</artifactId>
    <version>1.6.0</version>
</dependency>

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mistral-ai</artifactId>
    <version>1.6.0</version>
</dependency>
```

Gradle 프로젝트의 경우 `build.gradle`

```groovy
implementation 'dev.langchain4j:langchain4j:1.6.0'
implementation 'dev.langchain4j:langchain4j-mistral-ai:1.6.0'
```
#### API 키 설정
프로젝트에 Mistral AI API 키를 추가하세요. 다음 코드로 ```ApiKeys.java``` 클래스를 생성할 수 있습니다

```java
public class ApiKeys {
    public static final String MISTRALAI_API_KEY = System.getenv("MISTRAL_AI_API_KEY");
}
```
API 키를 환경 변수로 설정하는 것을 잊지 마세요.
```shell
export MISTRAL_AI_API_KEY=your-api-key #Unix 기반 OS의 경우
SET MISTRAL_AI_API_KEY=your-api-key #Windows OS의 경우
```
Mistral AI API 키를 얻는 방법에 대한 자세한 내용은 [여기](https://docs.mistral.ai/#api-access)에서 확인할 수 있습니다

## 임베딩
Mistral AI 임베딩 모델을 사용하면 문장을 임베딩할 수 있으며, 애플리케이션에서 사용하기 매우 간단합니다. Mistral AI 임베딩 모델 통합을 시작하는 데 도움이 되는 간단한 예제를 제공합니다.

클래스를 생성하고 다음 코드를 추가하세요.

```java
import dev.langchain4j.data.embedding.Embedding;
import dev.langchain4j.data.segment.TextSegment;
import dev.langchain4j.model.mistralai.MistralAiEmbeddingModel;
import dev.langchain4j.model.embedding.EmbeddingModel;
import dev.langchain4j.store.embedding.EmbeddingMatch;
import dev.langchain4j.store.embedding.EmbeddingStore;
import dev.langchain4j.store.embedding.inmemory.InMemoryEmbeddingStore;

import java.util.List;

public class HelloWorld {
    public static void main(String[] args) {
        EmbeddingModel embeddingModel = MistralAiEmbeddingModel.builder()
                .apiKey(System.getenv("MISTRAL_AI_API_KEY"))
                .modelName("mistral-embed")
                .build();

        // 간단한 예제를 위해 인메모리 스토어를 사용하지만, 프로덕션 환경에서는 호환되는 외부 스토어를 선택할 수 있습니다.
        EmbeddingStore<TextSegment> embeddingStore = new InMemoryEmbeddingStore<>();

        TextSegment segment1 = TextSegment.from("나는 축구를 좋아합니다.");
        Embedding embedding1 = embeddingModel.embed(segment1).content();
        embeddingStore.add(embedding1, segment1);

        TextSegment segment2 = TextSegment.from("오늘 날씨가 좋습니다.");
        Embedding embedding2 = embeddingModel.embed(segment2).content();
        embeddingStore.add(embedding2, segment2);

        String userQuery = "당신이 좋아하는 스포츠는 무엇인가요?";
        Embedding queryEmbedding = embeddingModel.embed(userQuery).content();
        EmbeddingSearchRequest searchRequest = EmbeddingSearchRequest.builder()
                .queryEmbedding(queryEmbedding)
                .maxResults(1)
                .build();
        EmbeddingSearchResult<TextSegment> searchResult = embeddingStore.search(searchRequest);
        EmbeddingMatch<TextSegment> embeddingMatch = searchResult.matches().get(0);

        System.out.println("질문: " + userQuery); // 당신이 좋아하는 스포츠는 무엇인가요?
        System.out.println("응답: " + embeddingMatch.embedded().text()); // 나는 축구를 좋아합니다.
    }
}
```
이 예제에서는 2개의 텍스트 세그먼트를 추가하지만, LangChain4j는 다양한 소스에서 문서를 로드하는 기본 지원을 제공합니다:
파일 시스템, URL, Amazon S3, Azure Blob Storage, GitHub, Tencent COS.
또한 LangChain4j는 여러 문서 유형 파싱을 지원합니다:
text, pdf, doc, xls, ppt.

출력은 다음과 유사합니다:

```plaintext
질문: 당신이 좋아하는 스포츠는 무엇인가요?
응답: 나는 축구를 좋아합니다.
```

물론 Mistral AI 임베딩을 RAG (검색 증강 생성) 기술과 결합할 수 있습니다.

[RAG](/tutorials/rag)에서 LangChain4j를 사용한 수집, 검색 및 고급 검색을 위한 RAG 기술 사용 방법을 배울 수 있습니다.

타임아웃, 모델 유형 및 모델 매개변수와 같은 많은 매개변수가 내부적으로 설정됩니다.
[모델 매개변수 설정](/tutorials/model-parameters)에서 이러한 매개변수를 명시적으로 설정하는 방법을 배울 수 있습니다.

### 더 많은 예제
더 많은 예제를 확인하려면 [langchain4j-examples](https://github.com/langchain4j/langchain4j-examples) 프로젝트에서 찾을 수 있습니다.

---
sidebar_position: 10
---

# JLama
[JLama Project](https://github.com/tjake/Jlama)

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
    <artifactId>langchain4j-jlama</artifactId>
    <version>1.6.0-beta12</version>
</dependency>

<dependency>
    <groupId>com.github.tjake</groupId>
    <artifactId>jlama-native</artifactId>
    <!-- 더 빠른 추론을 위해. linux-x86_64, macos-x86_64/aarch_64, windows-x86_64 지원
        OS와 아키텍처를 감지하려면 https://github.com/trustin/os-maven-plugin 사용 -->
    <classifier>${os.detected.name}-${os.detected.arch}</classifier>
    <version>${jlama.version}</version> <!-- langchain4j-jlama pom에서 가져온 버전 -->
</dependency>
```

Gradle 프로젝트의 경우 `build.gradle`

```groovy
implementation 'dev.langchain4j:langchain4j:1.6.0'
implementation 'dev.langchain4j:langchain4j-jlama:1.6.0-beta12'
```

## 임베딩
JLama 임베딩 모델을 사용하면 문장을 임베딩할 수 있으며, 애플리케이션에서 사용하기 매우 간단합니다.
JLama 임베딩 모델 통합을 시작하는 데 도움이 되는 간단한 예제를 제공합니다.
[Hugging Face](https://huggingface.co/models?library=safetensors&sort=trending)에서 `bert` 기반 모델을 사용할 수 있으며, `owner/model-name` 형식으로 지정할 수 있습니다.

클래스를 생성하고 다음 코드를 추가하세요.

```java
import dev.langchain4j.data.embedding.Embedding;
import dev.langchain4j.data.segment.TextSegment;
import dev.langchain4j.model.jlama.JlamaEmbeddingModel;
import dev.langchain4j.model.embedding.EmbeddingModel;
import dev.langchain4j.store.embedding.EmbeddingMatch;
import dev.langchain4j.store.embedding.EmbeddingStore;
import dev.langchain4j.store.embedding.inmemory.InMemoryEmbeddingStore;

import java.util.List;

public class HelloWorld {
    public static void main(String[] args) {
        EmbeddingModel embeddingModel = JlamaEmbeddingModel
                                        .modelName("intfloat/e5-small-v2")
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

물론 JLama 임베딩을 RAG (검색 증강 생성) 기술과 결합할 수 있습니다.

[RAG](/tutorials/rag)에서 LangChain4j를 사용한 수집, 검색 및 고급 검색을 위한 RAG 기술 사용 방법을 배울 수 있습니다.

타임아웃, 모델 유형 및 모델 매개변수와 같은 많은 매개변수가 내부적으로 설정됩니다.
[모델 매개변수 설정](/tutorials/model-parameters)에서 이러한 매개변수를 명시적으로 설정하는 방법을 배울 수 있습니다.

### 더 많은 예제
더 많은 예제를 확인하려면 [langchain4j-examples](https://github.com/langchain4j/langchain4j-examples) 프로젝트에서 찾을 수 있습니다.

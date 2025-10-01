---
sidebar_position: 15
---

# MongoDB Atlas

[MongoDB Atlas](https://www.mongodb.com/docs/atlas/)는 AWS, Azure, GCP에서 사용 가능한
완전 관리형 클라우드 데이터베이스입니다. MongoDB 문서 데이터에 대한 네이티브
벡터 검색과 전문 검색(BM25 알고리즘)을 지원합니다.

[Atlas Vector Search](https://www.mongodb.com/docs/atlas/atlas-vector-search/vector-search-overview/)
기능을 사용하면 MongoDB 문서에 임베딩을 저장하고, 벡터 검색 인덱스를 생성하며,
Hierarchical Navigable Small Worlds라는 근사 최근접 이웃 알고리즘으로 KNN 검색을
수행할 수 있습니다. LangChain4j와의 MongoDB 통합은 내부적으로
[`$vectorSearch`](https://www.mongodb.com/docs/atlas/atlas-vector-search/vector-search-stage/#mongodb-pipeline-pipe.-vectorSearch)
집계 스테이지를 사용하여 Atlas Vector Search를 구현합니다.

LangChain4j와 함께 Atlas Vector Search를 사용하여 데이터에 대한 의미론적
검색을 수행하고 간단한 RAG 구현을 구축할 수 있습니다. 이러한 작업 수행에 대한
전체 튜토리얼을 보려면 MongoDB Atlas 문서의 [LangChain4j 통합
시작하기](https://www.mongodb.com/docs/atlas/atlas-vector-search/ai-integrations/langchain4j/)
튜토리얼을 참조하세요.

## 필수 조건

Atlas Vector Search를 사용하려면 다음 MongoDB Server 버전을 실행하는 배포가 있어야
합니다:

-   6.0.11 이상
-   7.0.2 이상

MongoDB는 무료 영구 클러스터를 제공합니다. 계정 설정 및 배포 연결에 대해 자세히 알아보려면
[Atlas 시작하기](https://www.mongodb.com/docs/atlas/getting-started/) 튜토리얼을
참조하세요.

또한 무료 티어를 제공하는 [Voyage AI](https://www.voyageai.com/)와 같은
임베딩 모델을 제공하는 LLM 서비스에 대한 크레딧이 있는 API 키가 있어야 합니다.
RAG 애플리케이션의 경우 [OpenAI](https://openai.com/api/) 또는
[HuggingFace](https://huggingface.co/)의 모델과 같은 채팅 모델
기능이 있는 서비스에 대한 API 키도 필요합니다.

## 환경 및 설치

1. 선호하는 IDE에서 새 Java 애플리케이션을 생성합니다.
2. 애플리케이션에 다음 의존성을 추가하여 LangChain4j와 MongoDB Java Sync Driver를
   설치합니다:

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mongodb-atlas</artifactId>
</dependency>
<dependency>
    <groupId>org.mongodb</groupId>
    <artifactId>mongodb-driver-sync</artifactId>
    <version>5.4.0</version>
</dependency>
```

임베딩 모델에 대한 의존성도 설치해야 합니다. 예를 들어
Voyage AI:

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-voyage-ai</artifactId>
</dependency>
```

LangChain4j BOM 추가도 권장합니다:

```xml
<dependencyManagement>
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-bom</artifactId>
        <version>1.6.0-beta12</version>
        <type>pom</type>
    </dependency>
</dependencyManagement>
```

## MongoDB Atlas를 임베딩 스토어로 사용

1. [임베딩 모델](https://docs.langchain4j.dev/category/embedding-models)을 인스턴스화합니다.
2. MongoDB Atlas를 임베딩 스토어로 인스턴스화합니다.

`MongoDbEmbeddingStore` 인스턴스를 빌드할 때 `createIndex()` 메서드에
`true`를 전달하여 자동 인덱스 생성을 활성화할 수 있습니다.

```java
import com.mongodb.client.MongoClient;
import com.mongodb.client.MongoClients;
import dev.langchain4j.data.document.Metadata;
import dev.langchain4j.data.embedding.Embedding;
import dev.langchain4j.data.segment.TextSegment;
import dev.langchain4j.model.embedding.EmbeddingModel;
import dev.langchain4j.model.voyageai.VoyageAiEmbeddingModel;
import dev.langchain4j.store.embedding.EmbeddingMatch;
import dev.langchain4j.store.embedding.EmbeddingSearchRequest;
import dev.langchain4j.store.embedding.EmbeddingSearchResult;
import dev.langchain4j.store.embedding.filter.comparison.*;
import dev.langchain4j.store.embedding.mongodb.IndexMapping;
import dev.langchain4j.store.embedding.mongodb.MongoDbEmbeddingStore;
import org.bson.Document;

import java.io.*;
import java.util.*;

String embeddingApiKey = System.getenv("VOYAGE_AI_KEY");
String uri = System.getenv("MONGODB_URI");

EmbeddingModel embeddingModel = VoyageAiEmbeddingModel.builder()
        .apiKey(embeddingApiKey)
        .modelName("voyage-3")
        .build();

MongoClient mongoClient = MongoClients.create(uri);

System.out.println("임베딩 스토어를 인스턴스화하는 중...");

// 벡터 인덱스가 이미 존재하는 경우 false로 설정
Boolean createIndex = true;

IndexMapping indexMapping = IndexMapping.builder()
        .dimension(embeddingModel.dimension())
        .metadataFieldNames(new HashSet<>())
        .build();

MongoDbEmbeddingStore embeddingStore = MongoDbEmbeddingStore.builder()
        .databaseName("search")
        .collectionName("langchaintest")
        .createIndex(createIndex)
        .indexName("vector_index")
        .indexMapping(indexMapping)
        .fromClient(mongoClient)
        .build();
```

## MongoDB에 데이터 저장

이 코드는 문서를 임베딩 스토어에 저장하는 방법을 보여줍니다.
`embed()` 메서드는 문서의 `text` 필드 값에 대한 임베딩을 생성합니다.

```java
ArrayList<Document> docs = new ArrayList<>();

docs.add(new Document()
        .append("text", "Penguins are flightless seabirds that live almost exclusively below the equator. Some island-dwellers can be found in warmer climates.")
        .append("metadata", new Metadata(Map.of("website", "Science Direct"))));

docs.add(new Document()
        .append("text", "Emperor penguins are amazing birds. They not only survive the Antarctic winter, but they breed during the worst weather conditions on earth.")
        .append("metadata", new Metadata(Map.of("website", "Our Earth"))));

docs.add(...);

System.out.println("문서 임베딩 저장 중...");

for (Document doc : docs) {
    TextSegment segment = TextSegment.from(
            doc.getString("text"),
            doc.get("metadata", Metadata.class)
    );
    Embedding embedding = embeddingModel.embed(segment).content();
    embeddingStore.add(embedding, segment);
}
```

## 의미론적/유사성 검색 수행

이 코드는 쿼리를 벡터로 변환하고 의미적으로 유사한 문서를 반환하는
검색 요청을 생성하는 방법을 보여줍니다. 결과 `EmbeddingMatch` 인스턴스는
문서 내용과 각 결과가 쿼리와 얼마나 잘 일치하는지를 나타내는 점수를 포함합니다.

```java
String query = "펭귄은 어디에 사나요?";
Embedding queryEmbedding = embeddingModel.embed(query).content();

EmbeddingSearchRequest searchRequest = EmbeddingSearchRequest.builder()
        .queryEmbedding(queryEmbedding)
        .maxResults(3)
        .build();

System.out.println("쿼리 수행 중...");

EmbeddingSearchResult<TextSegment> searchResult = embeddingStore.search(searchRequest);
List<EmbeddingMatch<TextSegment>> matches = searchResult.matches();

for (EmbeddingMatch<TextSegment> embeddingMatch : matches) {
    System.out.println("Response: " + embeddingMatch.embedded().text());
    System.out.println("Author: " + embeddingMatch.embedded().metadata().getString("author"));
    System.out.println("Score: " + embeddingMatch.score());
}
```

### 메타데이터 필터링

`EmbeddingSearchRequest`를 빌드할 때 `filter()` 메서드를 사용하여
메타데이터 필터링을 구현할 수 있습니다. `filter()` 메서드는
[Filter](https://docs.langchain4j.dev/apidocs/dev/langchain4j/store/embedding/filter/Filter.html)에서
상속받은 매개변수를 받습니다.

이 코드는 `website` 값이 나열된 값 중 하나인 문서만을 위한
메타데이터 필터링을 구현합니다.

```java
EmbeddingSearchRequest searchRequest = EmbeddingSearchRequest.builder()
        .queryEmbedding(queryEmbedding)
        .filter(new IsIn("website", List.of("Our Earth", "Natural Habitats")))
        .maxResults(3)
        .build();
```

## RAG

MongoDB Atlas를 벡터 스토어로 사용하여 RAG를 구현하는 방법에 대한 지침을 보려면,
Atlas 문서의 LangChain4j 튜토리얼에서 [데이터를 사용하여 질문에 답변하기](https://www.mongodb.com/docs/atlas/atlas-vector-search/ai-integrations/langchain4j/#use-your-data-to-answer-questions)
섹션을 참조하세요.

## API 문서

-   [MongoDB Atlas 임베딩 스토어 통합](https://docs.langchain4j.dev/apidocs/dev/langchain4j/store/embedding/mongodb/package-summary.html)

-   [MongoDB Java Sync Driver](https://mongodb.github.io/mongo-java-driver/5.4/apidocs/mongodb-driver-sync/index.html)

## 유용한 링크

-   [LangChain4j 통합 시작하기](https://www.mongodb.com/docs/atlas/atlas-vector-search/ai-integrations/langchain4j/)
-   [LangChain4j로 RAG 애플리케이션 만들기](https://dev.to/mongodb/how-to-make-a-rag-application-with-langchain4j-1mad)

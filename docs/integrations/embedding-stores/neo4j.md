---
sidebar_position: 16
---



# Neo4j

[Neo4j](https://neo4j.com/)는 연결된 데이터를 관리하도록 설계된 고성능 오픈소스 그래프 데이터베이스입니다.
Neo4j의 네이티브 그래프 모델은 소셜 그래프, 추천 시스템, 지식 네트워크와 같은 복잡하고 고도로 상호 연결된 도메인을 모델링하는 데 이상적입니다.
LangChain4j와의 통합을 통해 [Neo4j Vector](https://github.com/neo4j-documentation/labs-pages/blob/publish/modules/genai-ecosystem/pages/vector-search.adoc) 기능을 Langchain4j 라이브러리에서 사용할 수 있습니다.

## Maven 의존성
```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-community-neo4j</artifactId>
    <version>${latest version here}</version>
</dependency>

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-community-neo4j-retriever</artifactId>
    <version>${latest version here}</version>
</dependency>

<!-- Spring Boot 스타터를 사용하려면 -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-community-neo4j-spring-boot-starter</artifactId>
    <version>${latest version here}</version>
</dependency>
```
## API

LangChain4j는 Neo4j 통합을 위해 다음 클래스를 제공합니다:
- `Neo4jEmbeddingStore`: EmbeddingStore 인터페이스를 구현하며, Neo4j 데이터베이스에서 벡터 임베딩을 저장하고 쿼리할 수 있게 합니다.
- `Neo4jText2CypherRetriever`: ContentRetriever 인터페이스를 구현하여 사용자 질문에서 Cypher 쿼리를 생성하고 실행하여 Neo4j 데이터베이스에서 콘텐츠 검색을 개선합니다. 자연어 질문을 Cypher 쿼리로 변환하며,
  [apoc.meta.data](https://neo4j.com/docs/apoc/current/overview/apoc.meta/apoc.meta.data) 프로시저를 통해 계산된 Neo4j 스키마를 활용합니다.
- `KnowledgeGraphWriter`: `LLMGraphTransformer`에서 오는 구조화된 데이터로부터 Neo4j 노드와 관계를 저장하는 클래스입니다.
LLMGraphTransformer는 하나 이상의 비구조화된 문서를 그래프로 변환하는 도구입니다. 이는 데이터베이스에 구애받지 않으며, 텍스트를 노드와 엣지 집합으로 변환하여 RedisGraph와 같은 다른 그래프 데이터베이스에서도 사용할 수 있습니다.
- `Neo4jEmbeddingStoreIngestor`: `ParentChildEmbeddingStoreIngestor` 인터페이스를 구현하며, 다단계 변환 파이프라인을 수행합니다: 문서를 변환하고, 세그먼트로 분할하고, 선택적으로 자식 세그먼트에 추가 변환을 적용하고, 임베딩을 생성하고, 부모-자식 관계와 임베딩을 모두 Neo4j에 저장합니다.
- `Neo4jChatMemoryStore`: Neo4j 그래프 데이터베이스에 대화 메시지를 저장하고 검색하는 `ChatMemoryStore` 인터페이스를 구현합니다. Neo4j 노드와 관계를 사용하여 효율적인 쿼리와 지속성으로 채팅 기록을 관리할 수 있습니다.

## 사용 예제

### Neo4jEmbeddingStore

`Neo4jEmbeddingStore` 인스턴스를 생성하는 방법은 다음과 같습니다:

```java
Neo4jEmbeddingStore embeddingStore = Neo4jEmbeddingStore.builder().<builderParameters>.build();
```

여기서 `<builderParameters>`는 `dimension`과 `driver` 또는 `withBasicAuth` 매개변수를 포함해야 하며, 다른 선택적 매개변수들도 포함할 수 있습니다.

전체 빌더 목록은 다음과 같습니다:

| 키                 | 기본값| 설명        |
| ------------------- |-----| --------------------- |
| `driver`            | *`withBasicAuth`가 설정되지 않은 경우 필수*   | [Java Driver 인스턴스](https://neo4j.com/docs/api/java-driver/current/org.neo4j.driver/org/neo4j/driver/Driver.html) |
| `withBasicAuth`     | *`driver`가 설정되지 않은 경우 필수*       | `uri`, `user`, `password`로부터 [Java Driver 인스턴스](https://neo4j.com/docs/api/java-driver/current/org.neo4j.driver/org/neo4j/driver/Driver.html)를 생성 |
| `dimension`         | *필수*    | 벡터의 차원  |
| `config`            | `org.neo4j.driver.SessionConfig.forDatabase("<databaseName>")`   | [SessionConfig 인스턴스](https://neo4j.com/docs/api/java-driver/current/org.neo4j.driver/org/neo4j/driver/SessionConfig.html)                                |
| `label`             | `"Document"`| 레이블 이름    |
| `embeddingProperty` | `"embedding"` | 임베딩 프로퍼티 이름 |
| `idProperty`        | `"id"` | ID 프로퍼티 이름  |
| `metadataPrefix`    | `""`       | 메타데이터 접두사   |
| `textProperty`      | `"text"`  | 텍스트 프로퍼티 이름 |
| `indexName`         | `"vector"` | 벡터 인덱스 이름  |
| `databaseName`      | `"neo4j"`| 데이터베이스 이름  |
| `retrievalQuery`    | `"RETURN properties(node) AS metadata, node.idProperty AS idProperty, node.textProperty AS textProperty, node.embeddingProperty AS embeddingProperty, score"`  | 검색 쿼리     |




따라서 `Neo4jEmbeddingStore` 인스턴스를 생성하려면 적절한 설정을 제공해야 합니다:
```java
// ---> 최소 임베딩 <---
Neo4jEmbeddingStore minimalEmbedding = Neo4jEmbeddingStore.builder()
    .withBasicAuth(NEO4J_CONNECTION_STRING, USERNAME, ADMIN_PASSWORD)
    .dimension(384)
    .build();

// ---> 사용자 정의 임베딩 <---
Neo4jEmbeddingStore customEmbeddingStore = Neo4jEmbeddingStore.builder()
        .withBasicAuth(NEO4J_CONNECTION_STRING, USERNAME, ADMIN_PASSWORD)
        .dimension(384)
        .indexName(CUSTOM_INDEX)
        .metadataPrefix(CUSTOM_METADATA_PREF)
        .label(CUSTOM_LABEL)
        .embeddingProperty(CUSTOM_PROP)
        .idProperty(CUSTOM_ID)
        .textProperty(CUSTOM_TEXT)
        .build();
```
그런 다음 다양한 방법으로 임베딩을 추가하고 검색할 수 있습니다:
```java
// ---> 최소 임베딩 추가 <---
Embedding embedding = embeddingModel.embed("embedText").content();
String id = minimalEmbedding.add(embedding); // 출력: 임베딩의 id

// ---> ID와 함께 최소 임베딩 추가 <---
String id = randomUUID();
Embedding embedding = embeddingModel.embed("embedText").content();
minimalEmbedding.add(id, embedding);

// ---> 세그먼트와 함께 임베딩 추가 <---
TextSegment segment = TextSegment.from(randomUUID());
Embedding embedding = embeddingModel.embed(segment.text()).content();
String id = minimalEmbedding.add(embedding, segment);

// ---> 세그먼트 및 메타데이터와 함께 임베딩 추가 <---
TextSegment segment = TextSegment.from(randomUUID(), Metadata.from(METADATA_KEY, "test-value"));
Embedding embedding = embeddingModel.embed(segment.text()).content();
String id = minimalEmbedding.add(embedding, segment);

// ---> 여러 임베딩 추가 <---
Embedding firstEmbedding = embeddingModel.embed("firstEmbedText").content();
Embedding secondEmbedding = embeddingModel.embed("secondEmbedText").content();
List<String> ids = minimalEmbedding.addAll(asList(firstEmbedding, secondEmbedding));

// ---> 세그먼트와 함께 여러 임베딩 추가 <---
TextSegment firstSegment = TextSegment.from("firstText");
Embedding firstEmbedding = embeddingModel.embed(firstSegment.text()).content();
TextSegment secondSegment = TextSegment.from("secondText");
Embedding secondEmbedding = embeddingModel.embed(secondSegment.text()).content();
List<String> ids = minimalEmbedding.addAll(
        asList(firstEmbedding, secondEmbedding),
        asList(firstSegment, secondSegment)
);
```
그런 다음 저장된 임베딩을 검색할 수 있습니다:
```java
// ---> 최대 결과와 함께 임베딩 검색 <---
String id = minimalEmbedding.add(embedding);
final EmbeddingSearchRequest request = EmbeddingSearchRequest.builder()
        .queryEmbedding(embedding)
        .maxResults(10)
        .build();
final List<EmbeddingMatch<TextSegment>> relevant = embeddingStore.search(request).matches();

// ---> 최소 점수와 함께 임베딩 검색 <---
Embedding embedding = embeddingModel.embed("embedText").content();
String id = minimalEmbedding.add(embedding);
final EmbeddingSearchRequest request = EmbeddingSearchRequest.builder()
        .queryEmbedding(embedding)
        .maxResults(10)
        .minScore(0.15)
        .build();
final List<EmbeddingMatch<TextSegment>> relevant = embeddingStore.search(request).matches();

// ---> 사용자 정의 메타데이터 접두사와 함께 임베딩 검색 <---
String metadataCompleteKey = CUSTOM_METADATA_PREF + METADATA_KEY;
TextSegment segment = TextSegment.from(randomUUID(), Metadata.from(METADATA_KEY, "test-value"));
Embedding embedding = embeddingModel.embed(segment.text()).content();
String id = customEmbeddingStore.add(embedding, segment);
final EmbeddingSearchRequest request = EmbeddingSearchRequest.builder()
        .queryEmbedding(embedding)
        .maxResults(10)
        .build();
final List<EmbeddingMatch<TextSegment>> relevant = embeddingStore.search(request).matches();

// ---> 사용자 정의 ID 프로퍼티와 함께 임베딩 검색 <---
String metadataCompleteKey = CUSTOM_METADATA_PREF + METADATA_KEY;
TextSegment segment = TextSegment.from(randomUUID(), Metadata.from(METADATA_KEY, "test-value"));
Embedding embedding = embeddingModel.embed(segment.text()).content();
String id = embeddingStore.add(embedding, segment);
final EmbeddingSearchRequest request = EmbeddingSearchRequest.builder()
                .queryEmbedding(embedding)
                .maxResults(10)
                .build();
final List<EmbeddingMatch<TextSegment>> relevant = embeddingStore.search(request).matches();

// ---> 여러 임베딩 검색 <---
List<String> ids = minimalEmbedding.addAll(asList(firstEmbedding, secondEmbedding));
final EmbeddingSearchRequest request = EmbeddingSearchRequest.builder()
        .queryEmbedding(firstEmbedding)
        .maxResults(10)
        .build();
final List<EmbeddingMatch<TextSegment>> relevant = embeddingStore.search(request).matches();

// ---> 세그먼트와 함께 여러 임베딩 검색 <---
List<String> ids = minimalEmbedding.addAll(
        asList(firstEmbedding, secondEmbedding),
        asList(firstSegment, secondSegment)
);
final EmbeddingSearchRequest request = EmbeddingSearchRequest.builder()
        .queryEmbedding(firstEmbedding)
        .maxResults(10)
        .build();
final List<EmbeddingMatch<TextSegment>> relevant = embeddingStore.search(request).matches();
```

벡터 인덱스와 전체 텍스트 인덱스를 모두 활용하는 하이브리드 검색을 사용하여 임베딩을 가져오려면:
```java
// ---> ID와 함께 임베딩 및 전체 텍스트 추가 <---
embeddingStore = Neo4jEmbeddingStore.builder()
        .withBasicAuth("<Bolt URL>", "<username>", "<password>")
        .dimension(384)
        .fullTextIndexName("movie_text")
        .fullTextQuery("Matrix")
        .autoCreateFullText(true)
        .label(LABEL_TO_SANITIZE)
        .build();

List<Embedding> embeddings =
        embeddingModel.embedAll(List.of(TextSegment.from("test"))).content();
        embeddingStore.addAll(embeddings);

final Embedding queryEmbedding = embeddingModel.embed("Matrix").content();

final EmbeddingSearchRequest embeddingSearchRequest = EmbeddingSearchRequest.builder()
        .queryEmbedding(queryEmbedding)
        .maxResults(1)
        .build();

final List<EmbeddingMatch<TextSegment>> matches =
        embeddingStore.search(embeddingSearchRequest).matches();

// ---> 자동 생성된 전체 텍스트와 함께 임베딩 검색 <---
final String fullTextIndexName = "movie_text";
final String label = "Movie";
final String fullTextSearch = "Matrix";
embeddingStore = Neo4jEmbeddingStore.builder()
        .withBasicAuth("<Bolt URL>", "<username>", "<password>")
        .dimension(384)
        .label(label)
        .indexName("movie_vector_idx")
        .fullTextIndexName(fullTextIndexName)
        .fullTextQuery(fullTextSearch)
        .build();
```

FULLTEXT 인덱스가 잘못된 경우 설명적인 예외가 발생합니다: 
```java
// ---> 잘못된 FULLTEXT와 함께 오류 처리 <---
Neo4jEmbeddingStore embeddingStore = Neo4jEmbeddingStore.builder()
        .withBasicAuth("<Bolt URL>", "<username>", "<password>")
        .dimension(384)
        .fullTextIndexName("full_text_with_invalid_retrieval")
        .fullTextQuery("Matrix")
        .autoCreateFullText(true)
        .fullTextRetrievalQuery("RETURN properties(invalid) AS metadata")
        .label(LABEL_TO_SANITIZE)
        .build();

List<Embedding> embeddings = embeddingModel.embedAll(List.of(TextSegment.from("test"))).content();
embeddingStore.addAll(embeddings);

final Embedding queryEmbedding = embeddingModel.embed("Matrix").content();

final EmbeddingSearchRequest embeddingSearchRequest = EmbeddingSearchRequest.builder()
        .queryEmbedding(queryEmbedding)
        .maxResults(3)
        .build();
embeddingStore.search(embeddingSearchRequest).matches();
// 이 검색은 ClientException을 발생시킵니다: ... Variable `invalid` not defined ...
```

`dev.langchain4j.store.embedding.filter.Filter` 클래스를 활용하여 메타데이터 필터링과 함께 검색을 실행하려면:
```java
// ---> ID와 함께 임베딩 추가 및 사전 필터 사용 여부에 따른 검색 <---
final List<TextSegment> segments = IntStream.range(0, 10)
                .boxed()
                .map(i -> {
                    if (i == 0) {
                        final Map<String, Object> metas =
                                Map.of("key1", "value1", "key2", 10, "key3", "3", "key4", "value4");
                        final Metadata metadata = new Metadata(metas);
                        return TextSegment.from(randomUUID(), metadata);
                    }
                    return TextSegment.from(randomUUID());
                })
                .toList();

final List<Embedding> embeddings = embeddingModel.embedAll(segments).content();
embeddingStore.addAll(embeddings, segments);

final And filter = new And(
        new And(new IsEqualTo("key1", "value1"), new IsEqualTo("key2", "10")),
        new Not(new Or(new IsIn("key3", asList("1", "2")), new IsNotEqualTo("key4", "value4"))));

TextSegment segmentToSearch = TextSegment.from(randomUUID());
Embedding embeddingToSearch =
        embeddingModel.embed(segmentToSearch.text()).content();
final EmbeddingSearchRequest requestWithFilter = EmbeddingSearchRequest.builder()
        .maxResults(5)
        .minScore(0.0)
        .filter(filter)
        .queryEmbedding(embeddingToSearch)
        .build();
final EmbeddingSearchResult<TextSegment> searchWithFilter = embeddingStore.search(requestWithFilter);
final List<EmbeddingMatch<TextSegment>> matchesWithFilter = searchWithFilter.matches();

final EmbeddingSearchRequest requestWithoutFilter = EmbeddingSearchRequest.builder()
        .maxResults(5)
        .minScore(0.0)
        .queryEmbedding(embeddingToSearch)
        .build();
final EmbeddingSearchResult<TextSegment> searchWithoutFilter = embeddingStore.search(requestWithoutFilter);
final List<EmbeddingMatch<TextSegment>> matchesWithoutFilter = searchWithoutFilter.matches();
```

임베딩 검색으로 검색된 데이터를 읽거나 쓰기 위한 후속 쿼리를 실행하려면 노드의 `embeddingId`를 활용할 수 있습니다.
예를 들면:
```java
// ... Neo4jEmbeddingStore 인스턴스 생성 ...
// ... 임베딩 추가.... 

final List<EmbeddingMatch<TextSegment>> results = embeddingStore.search(/*dev.langchain4j.store.embedding.EmbeddingSearchRequest instance*/)
        .matches();

// 후속 작업을 실행하기 위해 id를 검색
List<String> nodeIds = results.stream().map(dev.langchain4j.store.embedding.EmbeddingMatch:embeddingId).toList();

String cypher = """
        MATCH (d:Document)
        WHERE d.id IN $ids
        // -- 여기에 후속 쿼리, 예를 들어
        WITH (d)-[:CONNECTED_TO]->(o:OtherLabel) 
        RETURN o.id
    """;

// 후속 쿼리 실행
Map<String, Object> params = Map.of("ids", nodeIds);
final List<Record> list = session.run(cypher, params).list();
```

#### Spring Boot 스타터

**Spring Boot 스타터**를 생성하려면, Neo4j 스타터는 현재 다음과 같은 `application.properties`를 제공합니다:
```properties

# builder.dimension(dimension) 메서드
langchain4j.community.neo4j.dimension=<dimension>
# builder.withBasicAuth(uri, username, password) 메서드
langchain4j.community.neo4j.auth.uri=<boltURI>
langchain4j.community.neo4j.auth.user=<username>
langchain4j.community.neo4j.auth.password=<password>
# builder.label(label) 메서드
langchain4j.community.neo4j.label=<label>
# builder.indexName(indexName) 메서드
langchain4j.community.neo4j.indexName=<indexName>
# builder.metadataPrefix(metadataPrefix) 메서드
langchain4j.community.neo4j.metadataPrefix=<metadataPrefix>
# builder.embeddingProperty(embeddingProperty) 메서드
langchain4j.community.neo4j.embeddingProperty=<embeddingProperty>
# builder.idProperty(idProperty) 메서드
langchain4j.community.neo4j.idProperty=<idProperty>
# builder.textProperty(textProperty) 메서드
langchain4j.community.neo4j.textProperty=<textProperty>
# builder.databaseName(databaseName) 메서드
langchain4j.community.neo4j.databaseName=<databaseName>
# builder.retrievalQuery(retrievalQuery) 메서드
langchain4j.community.neo4j.retrievalQuery=<retrievalQuery>
# builder.awaitIndexTimeout(awaitIndexTimeout) 메서드
langchain4j.community.neo4j.awaitIndexTimeout=<awaitIndexTimeout>
```
스타터를 구성하면 다음과 같은 간단한 Spring Boot 프로젝트를 생성할 수 있습니다:
```java
@SpringBootApplication
public class SpringBootExample {

    public static void main(String[] args) {
        SpringApplication.run(SpringBootExample.class, args);
    }

    @Bean
    public AllMiniLmL6V2EmbeddingModel embeddingModel() {
        return new AllMiniLmL6V2EmbeddingModel();
    }
    
}

@RestController
@RequestMapping("/api/embeddings")
public class EmbeddingController {

    private final EmbeddingStore<TextSegment> store;
    private final EmbeddingModel model;

    public EmbeddingController(EmbeddingStore<TextSegment> store, EmbeddingModel model) {
        this.store = store;
        this.model = model;
    }

    // 임베딩 추가
    @PostMapping("/add")
    public String add(@RequestBody String text) {
        TextSegment segment = TextSegment.from(text);
        Embedding embedding = model.embed(text).content();
        return store.add(embedding, segment);
    }

    // 임베딩 검색
    @PostMapping("/search")
    public List<String> search(@RequestBody String query) {
        Embedding queryEmbedding = model.embed(query).content();
        EmbeddingSearchRequest request = EmbeddingSearchRequest.builder()
                .queryEmbedding(queryEmbedding)
                .maxResults(5)
                .build();
        return store.search(request).matches()
                .stream()
                .map(i -> i.embedded().text()).toList();
    }
}
```
쉽게 호출할 수 있는 API를 정의했습니다:
```shell
# 새로운 임베딩을 생성하고
# "Spring Boot" 레이블로 저장
curl -X POST localhost:8083/api/embeddings/add -H "Content-Type: text/plain" -d "embeddingTest"

# 처음 5개의 임베딩을 검색
curl -X POST localhost:8083/api/embeddings/search -H "Content-Type: text/plain" -d "querySearchTest"
```


### Neo4jText2CypherRetriever

`Neo4jText2CypherRetriever` 인스턴스를 생성하는 방법은 다음과 같습니다:

```java
Neo4jText2CypherRetriever retriever = Neo4jText2CypherRetriever.builder().<builderParameters>.build();
````

전체 빌더 목록은 다음과 같습니다:

| 키 | 기본값     | 설명 |
| ---------- |-------------------| ---------- |
| `graph`    | *필수*        | 아래 참조  |
| `chatModel` | *필수*        | 자연어 질문에서 Cypher 쿼리를 생성하는 데 사용되는 [ChatModel](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/model/chat/ChatModel.java) 구현 |
| `prompt`   | 아래 예제 참조 | chatModel과 함께 사용될 프롬프트 |
| `examples` | 빈 문자열      | 결과를 풍부하게 하고 개선하기 위한 추가 예제 |
| `maxRetries` | 3                 | Cypher 쿼리가 실패하거나 빈 결과를 반환할 경우의 추가 재시도 횟수                                                                                                                                           |

Neo4j에 연결하려면 다음과 같이 `Neo4jGraph` 클래스를 활용해야 합니다:

```java
// Neo4j Java Driver 연결 인스턴스
Driver driver = GraphDatabase.driver("<Bolt URL>", AuthTokens.basic("<username>", "<password>"));

Neo4jGraph neo4jGraph = Neo4jGraph.builder()
    .driver(driver)
    .build();
```

또는 `Neo4jEmbeddingStore`처럼 `withBasicAuth`를 사용합니다:

```java
Neo4jGraph neo4jGraph = Neo4jGraph.builder()
    .withBasicAuth("<Bolt URL>", "<username>", "<password>")
    .build();
```

그리고 빌더에 전달합니다:

```java
Neo4jGraph neo4jGraph = /* Neo4jGraph instance */;

// ChatModel 인스턴스, 예: OpenAiChatModel
ChatModel chatLanguageModel = OpenAiChatModel.builder()
        .apiKey(OPENAI_API_KEY)
        .modelName(GPT_4_O_MINI)
        .build();

// Neo4jText2CypherRetriever 인스턴스
Neo4jText2CypherRetriever retriever = Neo4jText2CypherRetriever.builder()
        .graph(neo4jGraph)
        .chatLanguageModel(chatLanguageModel)
        .build();
```

`sample`(컨텍스트 프롬프트에 반환할 예제 경로의 수) 및 `maxRels`(노드 레이블당 읽을 최대 관계 수)와 같은 매개변수를 조정하여 `Neo4jGraph` 동작을 추가로 사용자 정의할 수 있습니다.
이러한 매개변수는 선택 사항이며(기본값은 각각 `1000`과 `100`) 기본 동작을 선호하는 경우 생략할 수 있습니다.
이들은 특히 대규모 그래프에서 프롬프트 크기와 복잡도를 제어하는 데 유용합니다.

또한 `Neo4jGraph`를 사용하여 엔티티 스키마를 반환할 수 있습니다.
즉, 그래프의 구조를 설명하는 패턴, 노드 프로퍼티 및 관계 프로퍼티 목록을 반환합니다:

```java
final Neo4jGraph.StructuredSchema structuredSchema = graph.getStructuredSchema();

List<String> patterns = structuredSchema.patterns();
List<String> nodesProperties = structuredSchema.nodesProperties();
List<String> relationshipsProperties = structuredSchema.relationshipsProperties();

/*
예제 출력:
`patterns`: [(:Person)-[:WROTE]->(:Book)]
`nodesProperties`: [:Book {title: STRING}, :Person {name: STRING}]
`relationshipsProperties`: [:WROTE {year: 1986}]
*/
```

### `sample` 및 `maxRels`를 사용한 예제

```java
Neo4jGraph neo4jGraph = Neo4jGraph.builder()
    .driver(driver)
    .sample(3L) // 그래프 스키마에서 최대 3개의 예제 경로를 샘플링
    .maxRels(8L) // 시작 노드에서 최대 8개의 관계를 탐색
    .build();

Neo4jText2CypherRetriever retriever = Neo4jText2CypherRetriever.builder()
    .graph(neo4jGraph)
    .chatLanguageModel(chatLanguageModel)
    .build();
```


다음은 기본 예제입니다:
```java

// 데이터셋 생성, 예를 들어:
// CREATE (book:Book {title: 'Dune'})<-[:WROTE {when: date('1999')}]-(author:Person {name: 'Frank Herbert'})");


// Neo4jGraph 인스턴스 생성
Neo4jGraph neo4jGraph = Neo4jGraph.builder()
        .driver(/*<Neo4j Driver instance>*/)
        .build();

// Neo4jText2CypherRetriever 인스턴스 생성
Neo4jText2CypherRetriever retriever = Neo4jText2CypherRetriever.builder()
        .graph(neo4jGraph)
        .chatLanguageModel(chatLanguageModel)
        .build();

Query query = new Query("Who is the author of the book 'Dune'?");

// 결과 검색
List<Content> contents = retriever.retrieve(query);

System.out.println(contents.get(0).textSegment().text());
// 예제 출력: "Frank Herbert"
```
위의 코드는 다음 프롬프트 문자열로 채팅 요청을 실행합니다:
```text
Task:Generate Cypher statement to query a graph database.
Instructions
Use only the provided relationship types and properties in the schema.
Do not use any other relationship types or properties that are not provided.
Schema:

Node properties are the following:
:Book {title: STRING}
:Person {name: STRING}

Relationship properties are the following:
:WROTE {when: DATE}

The relationships are the following:
(:Person)-[:WROTE]->(:Book)

Note: Do not include any explanations or apologies in your responses.
Do not respond to any questions that might ask anything else than for you to construct a Cypher statement.
Do not include any text except the generated Cypher statement.
The question is: {{question}}
```
여기서 `question`은 "Who is the author of the book 'Dune'?"이고
`schema`는 apoc.meta.data 프로시저에 의해 처리되어 현재 Neo4j 스키마를 검색하고 문자열화합니다.
이 경우는
```text
Node properties are the following:
:Book {title: STRING}
:Person {name: STRING}

Relationship properties are the following:
:WROTE {when: DATE}

The relationships are the following:
(:Person)-[:WROTE]->(:Book)
----

필요한 경우 기본 프롬프트를 변경할 수도 있습니다:
[source,java]
----
Neo4jGraph neo4jGraph = /* Neo4jGraph instance */

Neo4jText2CypherRetriever.builder()
  .neo4jGraph(neo4jGraph)
  .promptTemplate("<custom prompt>")
  .build();
```


재시도 로직 없이 리트리버를 생성하려면 `maxRetries`를 `0`으로 설정합니다:

```java
Neo4jText2CypherRetriever retriever = Neo4jText2CypherRetriever.builder()
    .graph(graph)
    .chatModel(chatModel)
    .maxRetries(0) // 재시도 로직 비활성화
    .build();
```
This configuration is useful when you want deterministic behavior and do not want the retriever to attempt fallback queries if the Cypher generation fails. It’s typically recommended for scenarios where performance is critical or failure handling is managed externally.


Also use the `fromLLM("<question>")` method to leverage a `chatModel` with the following prompt to generate a natural language answer based on the retrieved context and Cypher query, where `{{context}}` is the schema retrieved from `Neo4jGraph`, `{{cypher}}` is the Cypher query generated by text-to-Cypher, and `{{question}}` is the argument passed to `fromLLM()`.
```
Based on the following context and the generated Cypher,
write an answer in natural language to the provided user's question:
Context: {{context}}
Generated Cypher: {{cypher}}
Question: {{question}}
Cypher query:
````

사용 예제:

```java
Neo4jText2CypherRetriever neo4jContentRetriever = Neo4jText2CypherRetriever.builder()
        .graph(graph)
        .chatModel(OPEN_AI_CHAT_MODEL)
        .build();

Query query = new Query("Who is the author of the book 'Dune'?");

String response = neo4jContentRetriever.fromLLM(query);
// example output: the author of the book 'Dune' is Frank Herbert

````



### KnowledgeGraphWriter

`KnowledgeGraphWriter`는 구조화된 지식 그래프 데이터를 Neo4j에 쓰기 위한 유틸리티 클래스입니다. 이는 비구조화된 문서에서 노드와 관계를 추출하는 `LLMGraphTransformer`에서 생성된 데이터와 함께 작동하도록 설계되었습니다.

이 writer는 특히 텍스트 데이터가 그래프 구조로 변환되고 선택적 문서 출처를 포함하여 Neo4j 데이터베이스에 효율적으로 저장되어야 하는 시나리오에 유용합니다.

#### 기능

- `GraphDocument` 인스턴스로부터 Neo4j에 노드와 관계를 저장합니다.
- 소스 문서 메타데이터와 콘텐츠의 선택적 저장을 지원합니다.
- 엔티티에 대한 고유 제약 조건을 자동으로 생성합니다.
- 레이블, 관계 타입, ID 및 텍스트 프로퍼티의 사용자 정의를 허용합니다.

`KnowledgeGraphWriter` 인스턴스를 생성하는 방법은 다음과 같습니다:

```java
KnowledgeGraphWriter writer = KnowledgeGraphWriter.builder().<builderParameters>.build();
```

#### 전체 빌더 목록은 다음과 같습니다:

| 빌더 메서드           | 설명                                                | 기본값    |
| ------------------------ | ---------------------------------------------------------- | ---------------- |
| `graph(Neo4jGraph)`      | Neo4j 그래프 연결을 설정합니다. (필수)                | -                |
| `label(String)`          | 노드에 대한 엔티티 레이블을 설정합니다.                           | `__Entity__`     |
| `relType(String)`        | 엔티티와 문서 사이의 관계 타입을 설정합니다. | `HAS_ENTITY`     |
| `idProperty(String)`     | 고유 식별자로 사용되는 프로퍼티 이름을 설정합니다.      | `id`             |
| `textProperty(String)`   | 문서 텍스트 저장에 사용되는 프로퍼티 이름을 설정합니다.     | `text`           |
| `constraintName(String)` | Neo4j의 고유성 제약 조건 이름을 설정합니다.       | `knowledge_cons` |



```java
Neo4jGraph graph = Neo4jGraph.builder()
    .withBasicAuth("bolt://localhost:7687", "neo4j", "password")
    .build();

KnowledgeGraphWriter writer = KnowledgeGraphWriter.builder()
    .graph(graph)
    .label("Entity")
    .relType("MENTIONS")
    .idProperty("id")
    .textProperty("text")
    .build();

List<GraphDocument> graphDocuments = ... // LLMGraphTransformer로부터 획득
writer.addGraphDocuments(graphDocuments, true); // 문서 소스를 포함하려면 true로 설정
````


### Neo4jEmbeddingStoreIngestor

`Neo4jEmbeddingStoreIngestor`는 Neo4j 그래프 데이터베이스에 임베딩과 관련 데이터를 저장하도록 설계된 특수 인제스터 클래스입니다. 다양한 지식 수집 및 검색 워크플로를 지원하기 위해 임베딩 저장, 쿼리 템플릿 및 프롬프트에 대한 구성 가능한 옵션을 제공합니다.

`Neo4jEmbeddingStoreIngestor` 인스턴스를 생성하는 방법은 다음과 같습니다:

```java
Neo4jEmbeddingStoreIngestor ingestor = Neo4jEmbeddingStoreIngestor.builder()
    .<builderParameters>
    .build();
```

여기서 `<builderParameters>`는 필수 요소인 `driver`와 `dimension`을 포함하며, 선택적 사용자 정의도 포함합니다.

전체 빌더 목록은 다음과 같습니다:

| 키                   | 기본값             | 설명                                                                                                                    |
| --------------------- | ------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| `driver`              | *필수*                | [Neo4j Java Driver 인스턴스](https://neo4j.com/docs/api/java-driver/current/org.neo4j.driver/org/neo4j/driver/Driver.html) |
| `retrievalQuery`      | 클래스 기본값 참조         | 임베딩 조회 중 엔티티를 검색하는 데 사용되는 Cypher 쿼리                                                                 |
| `entityCreationQuery` | 클래스 기본값 참조         | 임베딩과 함께 엔티티를 생성하기 위한 Cypher 쿼리                                                                             |
| `label`               | `"Child"`                 | 임베딩 노드에 대해 Neo4j에서 사용할 노드 레이블                                                                                 |
| `indexName`           | `"child_embedding_index"` | 임베딩 노드에 대한 인덱스 이름                                                                                          |
| `dimension`           | `384`                     | 임베딩 벡터의 차원                                                                                        |
| `systemPrompt`        | 클래스 기본값 참조         | LLM 기반 작업을 위한 시스템 프롬프트                                                                                             |
| `userPrompt`          | 클래스 기본값 참조         | LLM 기반 작업을 위한 사용자 프롬프트                                                                                               |


**필수 매개변수를 사용한 기본 사용법:**

```java
Neo4jEmbeddingStoreIngestor ingestor = Neo4jEmbeddingStoreIngestor.builder()
    .driver(neo4jDriver)
    .dimension(384)
    .build();
```

**사용자 정의 검색 및 생성 쿼리:**

```java
Neo4jEmbeddingStoreIngestor ingestor = Neo4jEmbeddingStoreIngestor.builder()
    .driver(neo4jDriver)
    .dimension(384)
    .retrievalQuery("MATCH (doc:Document) WHERE doc.id = $id RETURN doc")
    .entityCreationQuery("CREATE (doc:Document {id: $id, embedding: $embedding})")
    .label("Document")
    .indexName("document_embedding_index")
    .build();
```

**사용자 정의 시스템 및 사용자 프롬프트 사용:**

```java
Neo4jEmbeddingStoreIngestor ingestor = Neo4jEmbeddingStoreIngestor.builder()
    .driver(neo4jDriver)
    .dimension(384)
    .systemPrompt("You are an expert knowledge base ingestor.")
    .userPrompt("Please ingest the following content:")
    .build();
```


### Neo4j Ingestors for Specialized Use Cases

The following classes extend `Neo4jEmbeddingStoreIngestor` to provide pre-configured ingestion logic tailored to specific [GraphRAG](https://graphrag.com/reference/graphrag) patterns. Each ingestor comes with predefined Cypher queries and prompt templates, while still allowing builder-level customization.
All ingestors inherit the full builder API from `Neo4jEmbeddingStoreIngestor`.

#### SummaryGraphIngestor


To implement the [Global Community Summary Retriever concept](https://graphrag.com/reference/graphrag/global-community-summary-retriever/)
This ingestor extracts and stores concise summaries of documents in the graph using summarization prompts and stores them as nodes labeled `"Summary"` (by default), linked to the original document.

사용 예제:
```java
SummaryGraphIngestor ingestor = SummaryGraphIngestor.builder()
        .driver(driver)
        .embeddingModel(embeddingModel)
        .questionModel(chatModel)
        .documentSplitter(splitter)
        .build();
````

Unlike `Neo4jEmbeddingStoreIngestor`, it has the following default values:

- `query`: `"CREATE (:SummaryChunk $metadata)"`
- `systemPrompt`:
```text
You are generating concise and accurate summaries based on the information found in the text.
```

- `userPrompt`:
```text
Generate a summary of the following input:
{{input}}

Summary:
```

- `embeddingStore`:
```java
private static final String DEFAULT_RETRIEVAL = """
        MATCH (node)<-[:HAS_SUMMARY]-(parent)
        WITH parent, max(score) AS score, node // deduplicate parents
        RETURN parent.text AS text, score, properties(node) AS metadata
        ORDER BY score DESC
        LIMIT $maxResults""";

private static final String DEFAULT_PARENT_QUERY = """
        UNWIND $rows AS row
        MATCH (p:SummaryChunk {parentId: $parentId})
        CREATE (p)-[:HAS_SUMMARY]->(u:%1$s {%2$s: row.%2$s})
        SET u += row.%3$s
        WITH row, u
        CALL db.create.setNodeVectorProperty(u, $embeddingProperty, row.%4$s)
        RETURN count(*)""";

EmbeddingStore defaultEmbeddingStore = Neo4jEmbeddingStore.builder()
    .driver(driver)
    .retrievalQuery(DEFAULT_RETRIEVAL)
    .entityCreationQuery(DEFAULT_PARENT_QUERY)
    .label("Summary")
    .indexName("summary_embedding_index")
    .dimension(384)
    .build();
```

#### HypotheticalQuestionGraphIngestor

To implement the [Hypothetical Question Retriever concept](https://graphrag.com/reference/graphrag/hypothetical-question-retriever/) by generating and embedding hypothetical questions derived from content chunks. This improves semantic search accuracy, especially for indirect or abstract user questions.
It enhances retrieval when queries don’t directly match document phrasing.


Example usage:
```java
HypotheticalQuestionGraphIngestor ingestor = HypotheticalQuestionGraphIngestor.builder()
        .embeddingModel(embeddingModel)
        .driver(driver)
        .documentSplitter(splitter)
        .questionModel(chatModel)
        .embeddingStore(embeddingStore)
        .build();
```

Unlike `Neo4jEmbeddingStoreIngestor`, it has the following default values:

- `query`: `"CREATE (:QuestionChunk $metadata)"`
- `systemPrompt`:
```text
You are generating hypothetical questions based on the information found in the text.
Make sure to provide full context in the generated questions.
```

- `userPrompt`:
```text
Use the given format to generate hypothetical questions from the following input:
{{input}}

Hypothetical questions:
```

- `embeddingStore`:
```java
private static final String DEFAULT_RETRIEVAL = """
        MATCH (node)<-[:HAS_QUESTION]-(parent)
        WITH parent, max(score) AS score, node // deduplicate parents
        RETURN parent.text AS text, score, properties(node) AS metadata
        ORDER BY score DESC
        LIMIT $maxResults""";

private static final String DEFAULT_PARENT_QUERY = """
        UNWIND $rows AS question
        MATCH (p:QuestionChunk {parentId: $parentId})
        WITH p, question
        CREATE (q:%1$s {%2$s: question.%2$s})
        SET q += question.%3$s
        MERGE (q)<-[:HAS_QUESTION]-(p)
        WITH q, question
        CALL db.create.setNodeVectorProperty(q, $embeddingProperty, question.%4$s)
        RETURN count(*)""";

EmbeddingStore defaultEmbeddingStore = Neo4jEmbeddingStore.builder()
    .driver(driver)
    .retrievalQuery(DEFAULT_RETRIEVAL_QUERY)
    .entityCreationQuery(DEFAULT_PARENT_QUERY)
    .label("Child")
    .indexName("child_embedding_index")
    .dimension(384)
    .build();
```

#### ParentChildGraphIngestor

To implement the [Parent-Child Retriever concept](https://graphrag.com/reference/graphrag/parent-child-retriever/).
It's useful where semantic search is done on child nodes but results are anchored to parent documents.
This ingestor stores child chunks with embeddings and, by default, links them to parent nodes using `:HAS_CHILD` relationships. Ideal for retrieving relevant fragments while referencing the broader document context.


```java
ParentChildGraphIngestor ingestor = ParentChildGraphIngestor.builder()
        .embeddingModel(embeddingModel)
        .driver(driver)
        .documentSplitter(parentSplitter)
        .documentChildSplitter(childSplitter)
        .build();
```

Unlike `Neo4jEmbeddingStoreIngestor`, it has the following default values:

- `query`: `"CREATE (:ParentChunk $metadata)"`

- `embeddingStore`:
```java
private static final String DEFAULT_RETRIEVAL = """
        MATCH (node)<-[:HAS_CHILD]-(parent)
        WITH parent, collect(node.text) AS chunks, max(score) AS score
        RETURN parent.text + reduce(r = "", c in chunks | r + "\n\n" + c) AS text,
               score,
               properties(parent) AS metadata
        ORDER BY score DESC
        LIMIT $maxResults""";

private static final String DEFAULT_PARENT_QUERY = """
        UNWIND $rows AS row
        MATCH (p:ParentChunk {parentId: $parentId})
        CREATE (p)-[:HAS_CHILD]->(u:%1$s {%2$s: row.%2$s})
        SET u += row.%3$s
        WITH row, u
        CALL db.create.setNodeVectorProperty(u, $embeddingProperty, row.%4$s)
        RETURN count(*)""";

EmbeddingStore defaultEmbeddingStore = Neo4jEmbeddingStore.builder()
        .driver(driver)
        .retrievalQuery(DEFAULT_RETRIEVAL)
        .entityCreationQuery(DEFAULT_PARENT_QUERY)
        .label("Child")
        .indexName("child_embedding_index")
        .dimension(384)
        .build();
```



### Neo4jChatMemoryStore

`Neo4jChatMemoryStore` is a specialized chat memory implementation that stores and retrieves conversational messages in a Neo4j graph database. It supports managing chat history with efficient querying and persistence using Neo4j nodes and relationships.

Here is how to create a `Neo4jChatMemoryStore` instance:

```java
Neo4jChatMemoryStore chatMemoryStore = Neo4jChatMemoryStore.builder()
    .<builderParameters>
    .build();
```

Where `<builderParameters>` includes `driver` as required, and optional properties for label and node property names.

Here is the complete builder list:

| Key                      | Default Value      | Description                                                                                                                    |
| ------------------------ | ------------------ | ------------------------------------------------------------------------------------------------------------------------------ |
| `driver`                 | *Required*         | The [Neo4j Java Driver instance](https://neo4j.com/docs/api/java-driver/current/org.neo4j.driver/org/neo4j/driver/Driver.html) |
| `label`                  | `"ChatMessage"`    | The label used for chat message nodes in Neo4j                                                                                 |
| `idProperty`             | `"id"`             | The property name for the message ID                                                                                           |
| `conversationIdProperty` | `"conversationId"` | The property name identifying the conversation                                                                                 |
| `timestampProperty`      | `"timestamp"`      | The property name for message timestamps                                                                                       |

#### Examples

**Basic usage with required parameter:**

```java
Neo4jChatMemoryStore chatMemoryStore = Neo4jChatMemoryStore.builder()
    .driver(neo4jDriver)
    .build();
```

**Customizing node label and properties:**

```java
Neo4jChatMemoryStore chatMemoryStore = Neo4jChatMemoryStore.builder()
    .driver(neo4jDriver)
    .label("Message")
    .idProperty("messageId")
    .conversationIdProperty("convId")
    .timestampProperty("timeSent")
    .build();
```









### 간단한 흐름 예제
다음은 `Neo4jEmbeddingStore`와 `Neo4jText2CypherRetriever` API의 사용 흐름에 대한 몇 가지 예제입니다.
- `Neo4jEmbeddingStore`:
```java
private static final EmbeddingModel embeddingModel = new AllMiniLmL6V2EmbeddingModel();

public static void minimalEmbedding() {
    try (Neo4jContainer<?> neo4j = new Neo4jContainer<>("neo4j:5.26")) {
        neo4j.start();

        EmbeddingStore<TextSegment> minimalEmbedding = Neo4jEmbeddingStore.builder()
                .withBasicAuth(neo4j.getBoltUrl(), "neo4j", neo4j.getAdminPassword())
                .dimension(384)
                .build();


        TextSegment segment1 = TextSegment.from("I like football.", Metadata.from("test-key-1", "test-value-1"));
        Embedding embedding1 = embeddingModel.embed(segment1).content();

        TextSegment segment2 = TextSegment.from("The weather is good today.", Metadata.from("test-key-2", "test-value-2"));
        Embedding embedding2 = embeddingModel.embed(segment2).content();

        TextSegment segment3 = TextSegment.from("I like basketball.", Metadata.from("test-key-3", "test-value-3"));
        Embedding embedding3 = embeddingModel.embed(segment3).content();
        minimalEmbedding.addAll(
                List.of(embedding1, embedding2, embedding3),
                List.of(segment1, segment2, segment3)
        );

        Embedding queryEmbedding = embeddingModel.embed("What are your favourite sports?").content();
        final EmbeddingSearchRequest request = EmbeddingSearchRequest.builder()
                .queryEmbedding(queryEmbedding)
                .maxResults(2)
                .minScore(0.15)
                .build();
        List<EmbeddingMatch<TextSegment>> relevant = minimalEmbedding.search(request).matches();
        relevant.forEach(match -> {
            System.out.println(match.score()); // 0.8144289255142212
            System.out.println(match.embedded().text()); // I like football. 또는 I like basketball.
        });
    }
}

public static void customEmbeddingStore() {
    try (Neo4jContainer<?> neo4j = new Neo4jContainer<>("neo4j:5.26")) {
        neo4j.start();
        
        Neo4jEmbeddingStore customEmbeddingStore = Neo4jEmbeddingStore.builder()
                .withBasicAuth(neo4j.getBoltUrl(), "neo4j", neo4j.getAdminPassword())
                .dimension(384)
                .indexName("customidx")
                .label("CustomLabel")
                .embeddingProperty("customProp")
                .idProperty("customId")
                .textProperty("customText")
                .build();
        
        TextSegment segment1 = TextSegment.from("I like football.");
        Embedding embedding1 = embeddingModel.embed(segment1).content();
        customEmbeddingStore.add(embedding1, segment1);

        TextSegment segment2 = TextSegment.from("The weather is good today.");
        Embedding embedding2 = embeddingModel.embed(segment2).content();
        customEmbeddingStore.add(embedding2, segment2);

        Embedding queryEmbedding = embeddingModel.embed("What is your favourite sport?").content();
        final EmbeddingSearchRequest request = EmbeddingSearchRequest.builder()
                .queryEmbedding(queryEmbedding)
                .maxResults(1)
                .build();
        List<EmbeddingMatch<TextSegment>> relevant = customEmbeddingStore.search(request).matches();
        EmbeddingMatch<TextSegment> embeddingMatch = relevant.get(0);

        System.out.println(embeddingMatch.score()); // 0.8144289255142212
        System.out.println(embeddingMatch.embedded().text()); // I like football.
    }
}
```
- `Neo4jText2CypherRetriever`:
```java
    private final ChatLanguageModel chatLanguageModel;

    public void Neo4jText2CypherRetriever() {
        try (
                Neo4jContainer<?> neo4jContainer = new Neo4jContainer<>("neo4j:5.16.0")
                                                        .withoutAuthentication()
                                                        .withLabsPlugins("apoc")
        ) {
            neo4jContainer.start();
            try (Driver driver = GraphDatabase.driver(neo4jContainer.getBoltUrl(), AuthTokens.none())) {
                try (Neo4jGraph graph = Neo4jGraph.builder().driver(driver).build()) {
                    try (Session session = driver.session()) {
                        session.run("CREATE (book:Book {title: 'Dune'})<-[:WROTE]-(author:Person {name: 'Frank Herbert'})");
                    }
                    graph.refreshSchema();
                    
                    Neo4jText2CypherRetriever retriever = Neo4jText2CypherRetriever.builder()
                            .graph(graph)
                            .chatLanguageModel(chatLanguageModel)
                            .build();

                    Query query = new Query("Who is the author of the book 'Dune'?");

                    List<Content> contents = retriever.retrieve(query);

                    System.out.println(contents.get(0).textSegment().text()); // "Frank Herbert"
                }
            }
        }
    }
```
[예제 소스](https://github.com/langchain4j/langchain4j-examples/tree/main/neo4j-example/src/main/java)

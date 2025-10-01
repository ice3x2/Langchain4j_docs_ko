---
sidebar_position: 10
---

# Couchbase

https://www.couchbase.com/


## Maven 의존성

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-couchbase</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```

## API

- `CouchbaseEmbeddingStore`


## 예제

- [CouchbaseEmbeddingStoreExample](https://github.com/langchain4j/langchain4j-examples/blob/main/couchbase-example/src/main/java/CouchbaseEmbeddingStoreExample.java)

## Couchbase 임베딩 스토어
Couchbase langchain4j 통합은 각 임베딩을 별도의 문서에 저장하고 FTS 벡터 인덱스를 사용하여 저장된 벡터에 대한 쿼리를 수행합니다. 현재 임베딩과 메타데이터 저장, 그리고 임베딩 제거를 지원합니다. 이 튜토리얼 작성 시점에는 메타데이터로 벡터 검색 임베딩을 필터링하는 기능은 지원되지 않았습니다. 임베딩 스토어 통합은 여전히 활발히 개발 중이며, 제공되는 기본 구성은 프로덕션 사용에 권장되지 않음을 유의하시기 바랍니다.

### Couchbase 클러스터에 연결하기
빌더 클래스를 사용하여 Couchbase 임베딩 스토어를 초기화할 수 있습니다. 초기화에는 다음 매개변수가 필요합니다:
- 클러스터 연결 문자열
- 클러스터 사용자명
- 클러스터 비밀번호
- 임베딩을 저장할 버킷 이름
- 임베딩을 저장할 스코프 이름
- 임베딩을 저장할 컬렉션 이름
- 임베딩 스토어에서 사용할 FTS 벡터 인덱스 이름
- 저장할 벡터의 차원(길이)

다음 샘플 코드는 로컬에서 실행 중인 Couchbase 서버에 연결하는 임베딩 스토어를 초기화하는 방법을 보여줍니다:

```java
CouchbaseEmbeddingStore embeddingStore = CouchbaseEmbeddingStore.builder()
        .clusterUrl("localhost:8091")
        .username("Administrator")
        .password("password")
        .bucketName("langchain4j")
        .scopeName("_default")
        .collectionName("_default")
        .searchIndexName("test")
        .dimensions(512)
        .build();
```

샘플 소스 코드는 `testcontainers` 라이브러리를 사용하여 전용 Couchbase 서버를 시작합니다:

```java
CouchbaseContainer couchbaseContainer =
        new CouchbaseContainer(DockerImageName.parse("couchbase:enterprise").asCompatibleSubstituteFor("couchbase/server"))
                .withCredentials("Administrator", "password")
                .withBucket(testBucketDefinition)
                .withStartupTimeout(Duration.ofMinutes(1));

CouchbaseEmbeddingStore embeddingStore = CouchbaseEmbeddingStore.builder()
        .clusterUrl(couchbaseContainer.getConnectionString())
        .username(couchbaseContainer.getUsername())
        .password(couchbaseContainer.getPassword())
        .bucketName(testBucketDefinition.getName())
        .scopeName("_default")
        .collectionName("_default")
        .searchIndexName("test")
        .dimensions(384)
        .build();
```

### 벡터 인덱스
임베딩 스토어는 벡터 유사성 조회를 수행하기 위해 FTS 벡터 인덱스를 사용합니다. 클러스터에 존재하지 않는 벡터 인덱스 이름이 제공되면, 스토어는 제공된 초기화 설정을 기반으로 기본 구성으로 새 인덱스를 생성하려고 시도합니다. 생성된 인덱스의 설정을 수동으로 검토하고 특정 사용 사례에 맞게 조정하는 것이 권장됩니다. 벡터 검색 및 FTS 인덱스 구성에 대한 자세한 정보는 [Couchbase 문서](https://docs.couchbase.com/server/current/vector-search/vector-search.html)에서 찾을 수 있습니다.

### 임베딩 문서
통합 기능은 저장된 모든 임베딩에 고유한 `UUID` 기반 식별자를 자동으로 할당합니다. 다음은 임베딩 문서의 예입니다(가독성을 위해 벡터 필드 값은 생략했습니다):

```json
{
  "id": "f4831648-07ca-4c77-a031-75acb6c1cf2f",
  "vector": [
    ...
    0.037255168,
    -0.001608681
  ],
  "text": "text",
  "metadata": {
    "some": "value"
  },
  "score": 0
}
```

이러한 임베딩은 개발자가 선택한 임베딩 모델로 생성되며, 결과 벡터 값은 모델에 특화되어 있습니다.

## Couchbase에 임베딩 저장하기
임베딩 모델로 생성된 임베딩은 `CouchbaseEmbeddingStore` 클래스의 `add` 및 `addAll` 메서드를 사용하여 Couchbase에 저장할 수 있습니다:
```java
EmbeddingModel embeddingModel = new AllMiniLmL6V2EmbeddingModel();

TextSegment segment1 = TextSegment.from("I like football.");
Embedding embedding1 = embeddingModel.embed(segment1).content();
embeddingStore.add(embedding1, segment1);

TextSegment segment2 = TextSegment.from("The weather is good today.");
Embedding embedding2 = embeddingModel.embed(segment2).content();
embeddingStore.add(embedding2, segment2);

Thread.sleep(1000); // 임베딩이 저장되었는지 확실히 하기 위해
```

## 관련 임베딩 쿼리하기
스토어에 일부 임베딩을 추가한 후, 쿼리 벡터를 사용하여 스토어에서 관련 임베딩을 찾을 수 있습니다.
여기서는 임베딩 모델을 사용하여 "what is your favorite sport?"라는 문구에 대한 벡터를 생성합니다. 얻어진 벡터는 데이터베이스에서 가장 관련성 높은 답변을 찾는 데 사용됩니다:
```java
Embedding queryEmbedding = embeddingModel.embed("What is your favourite sport?").content();
EmbeddingSearchRequest searchRequest = EmbeddingSearchRequest.builder()
        .queryEmbedding(queryEmbedding)
        .maxResults(1)
        .build();
EmbeddingSearchResult<TextSegment> searchResult = embeddingStore.search(searchRequest);
EmbeddingMatch<TextSegment> embeddingMatch = searchResult.matches().get(0);
```

선택된 답변의 관련성 점수와 텍스트는 애플리케이션 출력에 출력할 수 있습니다:
```java
System.out.println(embeddingMatch.score()); // 0.81442887
System.out.println(embeddingMatch.embedded().text()); // "I like football." 출력
```

## 임베딩 삭제하기
Couchbase 임베딩 스토어는 식별자로 임베딩을 제거하는 것도 지원합니다. 예를 들어:
```java
embeddingStore.remove(embeddingMatch.id())
```

또는 모든 임베딩을 제거하려면:
```java
embeddingStore.removeAll();
```

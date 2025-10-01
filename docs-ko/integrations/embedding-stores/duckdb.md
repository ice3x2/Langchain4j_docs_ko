---
sidebar_position: 11
---

# DuckDB

https://duckdb.org/

## Maven 의존성

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-community-duckdb</artifactId>
    <version>${latest version here}</version>
</dependency>
```

## API

- `DuckDBEmbeddingStore`

## 예제

```java
// 모델과 스토어 초기화
var embeddingStore = DuckDBEmbeddingStore.inMemory();
var embeddingModel = new AllMiniLmL6V2QuantizedEmbeddingModel();

// 임베딩 생성
Stream.of(
            "DuckDB is an amazing database engine!",
            "Python really lack of typing :D")
    .forEach(text -> {
        var segment = TextSegment.from(text);
        var embedding = embeddingModel.embed(segment).content();
        embeddingStore.add(embedding, segment);
    });


// 검색 요청
var queryEmbedding = embeddingModel.embed("What is the best database engine").content();
var request = EmbeddingSearchRequest.builder()
               .queryEmbedding(queryEmbedding)
               .maxResults(1)
               .build();

var relevant = embeddingStore.search(request);
EmbeddingMatch<TextSegment> embeddingMatch = relevant.matches().get(0);

// 결과 표시
System.out.println(embeddingMatch.score()); // 0.8416415629618381
System.out.println(embeddingMatch.embedded().text()); // "DuckDB is an amazing database engine!" 출력
```

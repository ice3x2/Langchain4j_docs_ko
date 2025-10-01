---
sidebar_position: 8
---

# ClickHouse

[ClickHouse](https://clickhouse.com/)는 완전한 SQL 지원과 분석 쿼리 작성을 지원하는 다양한 함수를 갖춘 실시간 앱 및 분석을 위한 가장 빠르고 리소스 효율적인 오픈소스 데이터베이스입니다. 최근에 추가된 데이터 구조와 거리 검색 함수(cosineDistance 등) 및 [근사 최근접 이웃 검색 인덱스](https://clickhouse.com/docs/en/engines/table-engines/mergetree-family/annindexes)를 통해 ClickHouse를 SQL로 벡터를 저장하고 검색하는 고성능 확장 가능한 벡터 데이터베이스로 사용할 수 있습니다.

## Maven 의존성

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-community-clickhouse</artifactId>
    <version>${latest version here}</version>
</dependency>
```

## API

LangChain4j는 ClickHouse 클라이언트로 `client-v2`를 사용합니다. `ClickHouseEmbeddingStore` 인스턴스를 생성하려면 `ClickHouseSettings`를 제공해야 합니다:

```java
// 메타데이터 키를 ClickHouse 데이터 타입에 매핑
Map<String, ClickHouseDataType> metadataTypeMap = new HashMap<>();

ClickHouseSettings settings = ClickHouseSettings.builder()
    .url("http://localhost:8123")
    .table("langchain4j_table")
    .username(System.getenv("USERNAME"))
    .password(System.getenv("PASSWORD"))
    .dimension(embeddingModel.dimension())
    .metadataTypeMap(metadataTypeMap)
    .build();
```

그런 다음 임베딩 스토어를 생성할 수 있습니다:

```java
ClickHouseEmbeddingStore embeddingStore = ClickHouseEmbeddingStore.builder()
    .settings(settings)
    .build();
```

## 예제

- [ClickHouseEmbeddingStoreIT](https://github.com/langchain4j/langchain4j-community/blob/main/langchain4j-community-clickhouse/src/test/java/dev/langchain4j/community/store/embedding/clickhouse/ClickHouseEmbeddingStoreIT.java)

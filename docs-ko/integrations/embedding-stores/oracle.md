---
sidebar_position: 18
---

# Oracle
Oracle 임베딩 스토어는 Oracle Database의
[AI 벡터 검색 기능](https://docs.oracle.com/en/database/oracle/oracle-database/23/vecse/overview-ai-vector-search.html)과 통합됩니다.

## Maven 의존성

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-oracle</artifactId>
    <version>1.6.0-beta12</version>

</dependency>
```

## API

- `OracleEmbeddingStore`


## 예제

- [OracleEmbeddingStoreExample](https://github.com/langchain4j/langchain4j-examples/blob/main/oracle-example/src/main/java/OracleEmbeddingStoreExample.java)

## 사용법

이 스토어의 인스턴스는 빌더를 구성하여 생성할 수 있습니다. 빌더는
DataSource와 임베딩 테이블을 제공해야 합니다. 두 벡터 간의 거리는
두 벡터 사이 각도의 코사인을 측정하는 [코사인 유사도](https://docs.oracle.com/en/database/oracle/oracle-database/23/vecse/cosine-similarity.html)를
사용하여 계산됩니다.

Universal Connection Pool이나 Hikari와 같이 연결을 풀링하는 DataSource를
구성하는 것이 좋습니다. 연결 풀은 데이터베이스 연결을 반복적으로 생성하는
지연을 피할 수 있습니다.

데이터베이스에 임베딩 테이블이 이미 존재하는 경우 테이블 이름을 제공하세요.

```java
EmbeddingStore embeddingStore = OracleEmbeddingStore.builder()
   .dataSource(myDataSource)
   .embeddingTable("my_embedding_table")
   .build();
```

테이블이 아직 존재하지 않는 경우, CreateOption을 빌더에 전달하여
생성할 수 있습니다.

```java
EmbeddingStore embeddingStore = OracleEmbeddingStore.builder()
   .dataSource(myDataSource)
   .embeddingTable("my_embedding_table", CreateOption.CREATE_IF_NOT_EXISTS)
   .build();
```

기본적으로 임베딩 테이블은 다음 열을 가집니다:

| 이름 | 타입 | 설명 |
| ---- | ---- | ----------- |
| id | VARCHAR(36) | 기본 키. 임베딩 스토어에서 생성되는 UUID 문자열을 저장하는 데 사용 |
| embedding | VECTOR(*, FLOAT32) | 임베딩을 저장 |
| text | CLOB | 텍스트 세그먼트를 저장 |
| metadata | JSON | 메타데이터를 저장 |

기존 테이블의 열이 사전 정의된 열 이름과 일치하지 않거나
다른 열 이름을 사용하려면 EmbeddingTable 빌더를 사용하여
임베딩 테이블을 구성할 수 있습니다.

```java
OracleEmbeddingStore embeddingStore =
OracleEmbeddingStore.builder()
    .dataSource(myDataSource)
    .embeddingTable(EmbeddingTable.builder()
            .createOption(CREATE_OR_REPLACE) // use NONE if the table already exists
            .name("my_embedding_table")
            .idColumn("id_column_name")
            .embeddingColumn("embedding_column_name")
            .textColumn("text_column_name")
            .metadataColumn("metadata_column_name")
            .build())
    .build();
```

빌더를 사용하면 Index 클래스의 인스턴스를 제공하여 EmbeddingTable의
임베딩 및 메타데이터 열에 인덱스를 생성할 수 있습니다. Index 클래스의
인스턴스를 생성할 수 있는 두 개의 빌더가 있습니다: IVFIndexBuilder와 JSONIndexBuilder.

*IVFIndexBuilder*를 사용하면 EmbeddingTable의 임베딩 열에
**IVF (Inverted File Flat)** 인덱스를 구성할 수 있습니다.

```java
OracleEmbeddingStore embeddingStore =
    OracleEmbeddingStore.builder()
        .dataSource(myDataSource)
        .embeddingTable(EmbeddingTable.builder()
            .createOption(CreateOption.CREATE_OR_REPLACE) // use NONE if the table already exists
            .name("my_embedding_table")
            .idColumn("id_column_name")
            .embeddingColumn("embedding_column_name")
            .textColumn("text_column_name")
            .metadataColumn("metadata_column_name")
            .build())
        .index(Index.ivfIndexBuilder().createOption(CreateOption.CREATE_OR_REPLACE).build())
        .build();
```

*JSONIndexBuilder*를 사용하면 EmbeddingTable의 메타데이터 열 키에
**함수 기반 인덱스**를 구성할 수 있습니다.

```java
OracleEmbeddingStore.builder()
    .dataSource(myDataSource)
    .embeddingTable(EmbeddingTable.builder()
        .createOption(CreateOption.CREATE_OR_REPLACE) // use NONE if the table already exists
        .name("my_embedding_table")
        .idColumn("id_column_name")
        .embeddingColumn("embedding_column_name")
        .textColumn("text_column_name")
        .metadataColumn("metadata_column_name")
        .build())
    .index(Index.jsonIndexBuilder()
        .createOption(CreateOption.CREATE_OR_REPLACE)
        .key("name", String.class, JSONIndexBuilder.Order.ASC)
        .key("year", Integer.class, JSONIndexBuilder.Order.DESC)
        .build())
    .build();
```

Oracle AI 벡터 검색에 대한 자세한 내용은 [문서](https://docs.oracle.com/en/database/oracle/oracle-database/23/vecse/overview-ai-vector-search.html)를 참조하세요.

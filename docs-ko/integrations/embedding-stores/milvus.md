---
sidebar_position: 14
---

# Milvus

https://milvus.io/


## Maven 의존성

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-milvus</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```


## API

- `MilvusEmbeddingStore`

## 생성

`MilvusEmbeddingStore`를 생성하는 방법은 2가지가 있습니다:


1. 자동 MilvusServiceClient 생성으로 MilvusEmbeddingStore 생성: 지정된 호스트, 포트 및 인증 정보로 내부적으로 새 MilvusServiceClient를 설정하여 쉽게 설정할 수 있는 옵션입니다.


```java
MilvusEmbeddingStore store = MilvusEmbeddingStore.builder()

    .host("localhost")                         // Milvus 인스턴스 호스트
    .port(19530)                               // Milvus 인스턴스 포트
    .collectionName("example_collection")      // 컬렉션 이름
    .dimension(128)                            // 벡터 차원
    .indexType(IndexType.FLAT)                 // 인덱스 타입
    .metricType(MetricType.COSINE)             // 메트릭 타입
    .username("username")                      // Milvus 사용자명
    .password("password")                      // Milvus 패스워드
    .consistencyLevel(ConsistencyLevelEnum.EVENTUALLY)  // 일관성 레벨
    .autoFlushOnInsert(true)                   // 삽입 후 자동 플러시
    .idFieldName("id")                         // ID 필드명
    .textFieldName("text")                     // 텍스트 필드명
    .metadataFieldName("metadata")             // 메타데이터 필드명
    .vectorFieldName("vector")                 // 벡터 필드명
    .build();                                  // MilvusEmbeddingStore 인스턴스 빌드
```

2. 기존 MilvusServiceClient로 MilvusEmbeddingStore 생성: 이미 MilvusServiceClient가 있는 경우, 이 옵션을 사용하여 빌더에서 직접 사용할 수 있으며 사용자 정의 구성이 가능합니다.


```java

// 사용자 정의 MilvusServiceClient 설정
MilvusServiceClient customMilvusClient = new MilvusServiceClient(
    ConnectParam.newBuilder()
        .withHost("localhost")
        .withPort(19530)
        .build()
);

// 빌더에서 사용자 정의 클라이언트 사용
MilvusEmbeddingStore store = MilvusEmbeddingStore.builder()

    .milvusClient(customMilvusClient)          // 기존 Milvus 클라이언트 사용
    .collectionName("example_collection")      // 컬렉션 이름
    .dimension(128)                            // 벡터 차원
    .indexType(IndexType.FLAT)                 // 인덱스 타입
    .metricType(MetricType.COSINE)             // 메트릭 타입
    .consistencyLevel(ConsistencyLevelEnum.EVENTUALLY)  // 일관성 레벨
    .autoFlushOnInsert(true)                   // 삽입 후 자동 플러시
    .idFieldName("id")                         // ID 필드명
    .textFieldName("text")                     // 텍스트 필드명
    .metadataFieldName("metadata")             // 메타데이터 필드명
    .vectorFieldName("vector")                 // 벡터 필드명
    .build();                                  // MilvusEmbeddingStore 인스턴스 빌드


```


## 예제

- [MilvusEmbeddingStoreExample](https://github.com/langchain4j/langchain4j-examples/blob/main/milvus-example/src/main/java/MilvusEmbeddingStoreExample.java)

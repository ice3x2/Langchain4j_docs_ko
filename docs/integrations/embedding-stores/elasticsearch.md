---
sidebar_position: 12
---

# Elasticsearch

https://www.elastic.co/


## Maven 의존성

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-elasticsearch</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```


## API

`ElasticsearchEmbeddingStore`는 2개의 구현을 제공합니다:

* `ElasticsearchConfigurationKnn` 구성 클래스와 함께 근사 [kNN 쿼리](https://www.elastic.co/guide/en/elasticsearch/reference/current/query-dsl-knn-query.html) 사용 (기본값).
* `ElasticsearchConfigurationScript` 구성 클래스와 함께 [scriptScore 쿼리](https://www.elastic.co/guide/en/elasticsearch/reference/current/query-dsl-script-score-query.html) 사용. 이 구현은 코사인 유사도를 사용합니다.

### 공통 옵션

`ElasticsearchEmbeddingStore` 인스턴스를 생성하려면 Elasticsearch `RestClient`를 제공해야 합니다:

```java
String apiKey = "VnVhQ2ZHY0JDZGJrU...";
RestClient restClient = RestClient
    .builder(HttpHost.create("https://localhost:9200"))
    .setDefaultHeaders(new Header[]{
        new BasicHeader("Authorization", "ApiKey " + apiKey)
    })
    .build();
```

**참고:**

> RestClient 인스턴스를 생성하는 방법은 [Elasticsearch 문서](https://www.elastic.co/guide/en/elasticsearch/client/java-api-client/current/connecting.html)를 참조하세요.

그런 다음 임베딩 스토어를 생성할 수 있습니다. 기본적으로 근사 kNN 쿼리 구현을 사용합니다.

```java
ElasticsearchEmbeddingStore store = ElasticsearchEmbeddingStore.builder()
        .restClient(restClient)
        .build();
```

### ElasticsearchConfigurationKnn 구성 (기본값)

위의 코드는 다음과 동일합니다:

```java
ElasticsearchEmbeddingStore store = ElasticsearchEmbeddingStore.builder()
        .configuration(ElasticsearchConfigurationKnn.builder().build())
        .restClient(restClient)
        .build();
```

### ElasticsearchConfigurationScript 구성

이전 방식이지만 더 느린 동작을 사용하려면 `ElasticsearchConfigurationScript` 구성 클래스를 사용할 수 있습니다:

```java
ElasticsearchEmbeddingStore store = ElasticsearchEmbeddingStore.builder()
        .configuration(ElasticsearchConfigurationScript.builder().build())
        .restClient(restClient)
        .build();
```

## 예제

- [ElasticsearchEmbeddingStoreExample](https://github.com/langchain4j/langchain4j-examples/blob/main/elasticsearch-example/src/main/java/ElasticsearchEmbeddingStoreExample.java)

---
sidebar_position: 20
---

# Pinecone

https://www.pinecone.io/


## Maven 의존성

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-pinecone</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```

## 알려진 문제

- https://github.com/langchain4j/langchain4j/issues/1948
Pinecone은 모든 숫자를 [부동소수점 값](https://docs.pinecone.io/guides/data/filter-with-metadata#supported-metadata-types)으로 저장하므로,
`Metadata`에 저장된 `Integer`와 `Long` 값(예: 1746714878034235396)이
손상되어 잘못된 숫자로 반환될 수 있습니다!
가능한 해결 방법: integer/double 값을 `Metadata`에 저장하기 전에 `String`으로 변환하세요.
이 경우 메타데이터 필터링이 제대로 작동하지 않을 수 있다는 점에 유의하세요!

## API

- `PineconeEmbeddingStore`


## 예제

- [PineconeEmbeddingStoreExample](https://github.com/langchain4j/langchain4j-examples/blob/main/pinecone-example/src/main/java/PineconeEmbeddingStoreExample.java)

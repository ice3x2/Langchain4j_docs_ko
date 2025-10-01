---
sidebar_position: 1
---

# 인메모리

LangChain4j는 `EmbeddingStore` 인터페이스의 간단한 인메모리 구현을 제공합니다:
`InMemoryEmbeddingStore`.
이는 빠른 프로토타이핑과 간단한 사용 사례에 유용합니다.
`Embedding`과 관련 `TextSegment`를 메모리에 보관합니다.
검색도 메모리에서 수행됩니다.
JSON 문자열이나 파일로 영구 저장 및 복원할 수도 있습니다.

### Maven 의존성

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j</artifactId>
    <version>1.6.0</version>
</dependency>
```

## API

- `InMemoryEmbeddingStore`


## 영구 저장

`InMemoryEmbeddingStore`는 JSON 문자열이나 파일로 직렬화할 수 있습니다:
```java
InMemoryEmbeddingStore<TextSegment> embeddingStore = new InMemoryEmbeddingStore<>();
embeddingStore.addAll(embeddings, embedded);

String serializedStore = embeddingStore.serializeToJson();
InMemoryEmbeddingStore<TextSegment> deserializedStore = InMemoryEmbeddingStore.fromJson(serializedStore);

String filePath = "/home/me/store.json";
embeddingStore.serializeToFile(filePath);
InMemoryEmbeddingStore<TextSegment> deserializedStore = InMemoryEmbeddingStore.fromFile(filePath);
```

## 예제

- [InMemoryEmbeddingStoreExample](https://github.com/langchain4j/langchain4j-examples/blob/main/other-examples/src/main/java/embedding/store/InMemoryEmbeddingStoreExample.java)

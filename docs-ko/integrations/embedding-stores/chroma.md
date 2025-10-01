---
sidebar_position: 7
---

# Chroma

https://www.trychroma.com/


## Maven 의존성

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-chroma</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```

## API

- `ChromaEmbeddingStore`


## 예제

- [ChromaEmbeddingStoreExample](https://github.com/langchain4j/langchain4j-examples/blob/main/chroma-example/src/main/java/ChromaEmbeddingStoreExample.java)

## 현재 제한사항

- Chroma는 영숫자 메타데이터의 크거나 작은 비교로 필터링할 수 없으며, int와 float만 지원됩니다
- Chroma는 다음과 같이 *not* 필터링을 수행합니다: "key"가 "a"와 같지 않음으로 필터링하면, 실제로 "key" != "a" 값을 가진 모든 항목이 반환되지만, "key" 메타데이터가 없는 항목은 반환되지 않습니다!

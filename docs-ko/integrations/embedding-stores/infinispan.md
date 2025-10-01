---
sidebar_position: 13
---

# Infinispan

Infinispan은 오픈소스(Apache 2) 인메모리 키-값 데이터베이스이자 캐시로, 일반 텍스트부터
구조화된 객체까지 거의 모든 유형의 데이터를 저장할 수 있으며, 고성능, 확장성, 저지연 데이터 접근을 위해 설계되었습니다.
임베디드 모드와 클라이언트-서버 모드를 모두 지원하여, 애플리케이션에서
로컬 캐시 또는 원격 서버 데이터베이스로 사용할 수 있습니다.

Infinispan은 Java로 구축되었으며 지속성, 트랜잭션,
쿼리(전문 검색 및 벡터 검색 포함), 클러스터링, Protobuf 기반 데이터 인덱싱 지원 등의 기능을 제공합니다. 이를 통해
단순한 캐싱부터 마이크로서비스와 AI 애플리케이션의 복잡한 실시간 데이터 처리까지
다양한 사용 사례에 적합합니다.

자세한 내용은 https://infinispan.org/ 참조

Infinispan Server 15.2 버전 이상부터 메타데이터 필터링이 지원됩니다.

## Maven 의존성

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-infinispan</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```


## API

- `InfinispanEmbeddingStore`


## 예제

- [InfinispanEmbeddingStoreExample](https://github.com/langchain4j/langchain4j-examples/blob/main/infinispan-example/src/main/java/InfinispanEmbeddingStoreExample.java)

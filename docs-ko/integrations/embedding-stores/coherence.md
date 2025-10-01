---
sidebar_position: 9
---

# Oracle Coherence

https://coherence.community/

## Maven 의존성

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-coherence</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```

`langchain4j-coherence` 모듈은 다양한 Coherence 버전과 작동하므로 Coherence를 제공된 의존성으로 가지고 있습니다.
개발자는 Community Edition 또는 Commercial 버전 중 관련 Coherence 의존성을 포함해야 합니다.
Coherence CE는 `com.oracle.coherence.ce`의 groupId를 가지며, 상용 버전은 `com.oracle.coherence`의 groupId를 가집니다.

예를 들어, Community Edition (CE)을 사용하려면 의존성 관리 섹션에 Coherence BOM을 추가한 다음 Coherence를 의존성으로 추가합니다. 그러면 필요에 따라 다른 Coherence 모듈을 프로젝트에 추가할 수 있습니다.

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>com.oracle.coherence.ce</groupId>
            <artifactId>coherence-bom</artifactId>
            <version>24.09</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependencies>
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-coherence</artifactId>
        <version>1.6.0-beta12</version>
    </dependency>
    <dependency>
        <groupId>com.oracle.coherence.ce</groupId>
        <artifactId>coherence</artifactId>
    </dependency>
</dependencies>
```

## API

- `CoherenceEmbeddingStore`
- `CoherenceChatMemoryStore`

## 예제

- [CoherenceEmbeddingStoreExample](https://github.com/langchain4j/langchain4j-examples/blob/main/oracle-coherence-example/src/main/java/CoherenceEmbeddingStoreExample.java)

---
sidebar_position: 22
---

# Redis

https://redis.io/


## Maven 의존성

일반 Java 또는 Spring Boot 애플리케이션에서 LangChain4j와 함께 Redis를 사용할 수 있습니다.

### 일반 Java

:::note
`1.0.0-beta1`부터 `langchain4j-redis`는 `langchain4j-community`로 이전되어
`langchain4j-community-redis`로 이름이 변경되었습니다.
:::

`1.0.0-beta1` 이전:

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-redis</artifactId>
    <version>${previous version here}</version>
</dependency>
```

`1.0.0-beta1` 이후:

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-community-redis</artifactId>
    <version>${latest version here}</version>
</dependency>
```

### Spring Boot

:::note
`1.0.0-beta1`부터 `langchain4j-redis-spring-boot-starter`는 `langchain4j-community`로 이전되어
`langchain4j-community-redis-spring-boot-starter`로 이름이 변경되었습니다.
:::

`1.0.0-beta1` 이전:

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-redis-spring-boot-starter</artifactId>
    <version>${previous version here}</version>
</dependency>
```

`1.0.0-beta1` 이후:

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-community-redis-spring-boot-starter</artifactId>
    <version>${latest version here}</version>
</dependency>
```

또는 BOM을 사용하여 의존성을 일관되게 관리할 수 있습니다:

```xml

<dependencyManagement>
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-community-bom</artifactId>
        <version>${latest version here}</version>
        <type>pom</type>
        <scope>import</scope>
    </dependency>
</dependencyManagement>
```


## API

- `RedisEmbeddingStore`


## 예제

- [RedisEmbeddingStoreExample](https://github.com/langchain4j/langchain4j-examples/blob/main/redis-example/src/main/java/RedisEmbeddingStoreExample.java)

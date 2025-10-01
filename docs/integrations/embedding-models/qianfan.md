---
sidebar_position: 18
---

# Qianfan

[百度智能云千帆大模型](https://console.bce.baidu.com/qianfan/ais/console/applicationConsole/application)
![image](https://github.com/langchain4j/langchain4j/assets/95265298/600f8006-4484-4a75-829c-c8c16a3130c2)

## Maven 의존성

Plain Java 또는 Spring Boot 애플리케이션에서 LangChain4j와 함께 Qianfan을 사용할 수 있습니다.

### Plain Java

:::note
`1.0.0-alpha1`부터 `langchain4j-qianfan`이 `langchain4j-community`로 이전되고 `langchain4j-community-qianfan`으로 이름이 변경되었습니다.
:::

`1.0.0-alpha1` 이전:

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-qianfan</artifactId>
    <version>${이전 버전 입력}</version>
</dependency>
```

`1.0.0-alpha1` 이후:

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-community-qianfan</artifactId>
    <version>${최신 버전 입력}</version>
</dependency>
```

### Spring Boot

:::note
`1.0.0-alpha1`부터 `langchain4j-qianfan-spring-boot-starter`가 `langchain4j-community`로 이전되고
`langchain4j-community-qianfan-spring-boot-starter`로 이름이 변경되었습니다.
:::

`1.0.0-alpha1` 이전:

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-qianfan-spring-boot-starter</artifactId>
    <version>${이전 버전 입력}</version>
</dependency>
```

`1.0.0-alpha1` 이후:

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-community-qianfan-spring-boot-starter</artifactId>
    <version>${최신 버전 입력}</version>
</dependency>
```

또는 BOM을 사용하여 의존성을 일관성 있게 관리할 수 있습니다:

```xml

<dependencyManagement>
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-community-bom</artifactId>
        <version>${최신 버전 입력}</version>
        <type>pom</type>
        <scope>import</scope>
    </dependency>
</dependencyManagement>
```

## API

- `QianfanEmbeddingModel`


## 예제

- [QianfanEmbeddingModelIT](https://github.com/langchain4j/langchain4j-community/blob/main/models/langchain4j-community-qianfan/src/test/java/dev/langchain4j/community/model/qianfan/QianfanEmbeddingModelIT.java)

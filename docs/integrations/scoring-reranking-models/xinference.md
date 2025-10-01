---
sidebar_position: 6
---

# Xinference

- https://inference.readthedocs.io/


## Maven 의존성

`0.37.0` 이상:

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-community-xinference</artifactId>
    <version>${최신 버전}</version>
</dependency>
```

또는, BOM을 사용하여 의존성을 일관되게 관리할 수 있습니다:

```xml
<dependencyManagement>
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-community-bom</artifactId>
        <version>${최신 버전}</version>
        <type>pom</type>
        <scope>import</scope>
    </dependency>
</dependencyManagement>
```

## API

- `XinferenceScoringModel`


## 예제

- [XinferenceScoringModelIT](https://github.com/langchain4j/langchain4j-community/blob/main/models/langchain4j-community-xinference/src/test/java/dev/langchain4j/community/model/xinference/XinferenceScoringModelIT.java)

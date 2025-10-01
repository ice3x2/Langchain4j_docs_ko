---
sidebar_position: 7
---

# Xinference

- https://inference.readthedocs.io/

Xinference는 대규모 언어 모델(LLM), 음성 인식 모델 및 멀티모달 모델을 배포하고 제공하기 위한 강력하고 다양한 추론 플랫폼입니다. 다양한 오픈 소스 모델을 지원하며, 로컬 및 분산 환경에서 실행할 수 있습니다.

## Maven 의존성

프로젝트에 Xinference 이미지 모델 지원을 추가하려면 다음 의존성을 포함하세요.

`1.0.0-alpha1` 버전 이상:

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-community-xinference</artifactId>
    <version>${latest version here}</version>  <!-- 최신 버전으로 교체하세요 -->
</dependency>
```

또는, BOM(Bill of Materials)을 사용하여 의존성을 일관되게 관리할 수 있습니다:

```xml
<dependencyManagement>
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-community-bom</artifactId>
        <version>${latest version here}</version>  <!-- 최신 버전으로 교체하세요 -->
        <type>pom</type>
        <scope>import</scope>
    </dependency>
</dependencyManagement>
```

## API 클래스

Xinference 통합에서 사용할 수 있는 주요 클래스:

- `XinferenceImageModel` - 이미지 생성 모델을 위한 클래스


## 예제 코드

실제 사용 예제는 다음 통합 테스트를 참조하세요:

- [XinferenceImageModelIT](https://github.com/langchain4j/langchain4j-community/blob/main/models/langchain4j-community-xinference/src/test/java/dev/langchain4j/community/model/xinference/XinferenceImageModelIT.java) - Xinference 이미지 모델 사용 예제

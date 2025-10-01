---
sidebar_position: 31
---

# JSON 코덱

LangChain4j는 "도구"와 "구조화된 출력" 기능에서 사용되는 내부 JSON 직렬화기(기본값은 Jackson)를 포함하고 있습니다.

기본 직렬화기는 대부분의 경우에 잘 작동합니다. 하지만 특정 환경에서는 다른 의존성 때문에 기본 Jackson 직렬화기가 오류를 생성할 수 있습니다. 예를 들어 Jetbrains/IntelliJ 플러그인 개발자들이 이런 경우에 해당합니다.

자체 JSON 직렬화기(JSON 코덱)를 제공해야 하는 경우 다음 단계를 따르세요:

1. 프로젝트에 `dev.langchain4j.spi.json.JsonCodecFactory` 구현체를 만드세요

이 예제에서는 팩토리 클래스가 `example.MyJsonCodecFactory`라고 가정하겠습니다.

LangChain4j가 내부적으로 사용하는 기본 코덱인 `dev.langchain4j.internal.JacksonJsonCodec`을 확인하고 필요에 맞게 수정할 수 있습니다.

2. SPI 프로바이더 구성 파일을 추가하세요

리소스 폴더(예: `src/main/resources`)에 `META-INF/services` 폴더를 추가하고 `dev.langchain4j.spi.json.JsonCodecFactory`라는 파일을 만드세요. 이 파일의 내용은 팩토리 구현체의 FQDN이어야 합니다. 우리 예제에서는 다음과 같습니다:

```
example.MyJsonCodecFactory
```

## 주의 사항

`dev.langchain4j.spi.json.JsonCodecFactory`는 LangChain4j의 내부 사용을 위해 표시되어 있습니다. 이 접근 방식은 사용자 정의 JSON 코덱이 확실히 필요한 환경에서만 사용해야 합니다.
---
sidebar_position: 29
---

# Kotlin 지원

[Kotlin](https://kotlinlang.org)은 JVM(및 기타 플랫폼)을 대상으로 하는 정적 타입 언어로, Java 라이브러리와의 원활한 [상호 운용성](https://kotlinlang.org/docs/reference/java-interop.html)을 통해 간결하고 우아한 코드를 작성할 수 있습니다.
LangChain4j는 Kotlin [확장](https://kotlinlang.org/docs/extensions.html)과 [타입 안전 빌더](https://kotlinlang.org/docs/type-safe-builders.html)를 활용하여 Kotlin 전용 편의 기능으로 Java API를 향상시킵니다. 이를 통해 사용자는 Kotlin에 맞게 조정된 추가 기능으로 기존 Java 클래스를 확장할 수 있습니다.

## 시작하기

프로젝트 의존성에 `langchain4j-kotlin` 모듈을 추가하세요:
```xml
 <dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-kotlin</artifactId>
    <version>[LATEST_VERSION]</version>
</dependency>
```

데이터 클래스를 사용하려면 클래스패스에 [Jackson module kotlin](https://github.com/FasterXML/jackson-module-kotlin)이 있는지 확인하세요. Maven의 경우 런타임 의존성을 추가하세요:

```xml
 <dependency>
    <groupId>com.fasterxml.jackson.module</groupId>
    <artifactId>jackson-module-kotlin</artifactId>
    <version>[LATEST_VERSION]</version>
    <scope>runtime</scope>
</dependency>
```

## ChatModel 확장

이 Kotlin 코드는 LangChain4j의 [`ChatModel`](https://docs.langchain4j.dev/tutorials/chat-and-language-models)과 상호작용하기 위해 [코루틴과 suspend 함수](https://kotlinlang.org/docs/coroutines-basics.html) 및 [타입 안전 빌더](https://kotlinlang.org/docs/type-safe-builders.html)를 사용하는 방법을 보여줍니다.

```kotlin
val model = OpenAiChatModel.builder()
    .apiKey("YOUR_API_KEY")
    // 여기에 더 많은 구성 매개변수 추가 ...
    .build()

CoroutineScope(Dispatchers.IO).launch {
    val response = model.chat {
        messages += systemMessage("당신은 도움이 되는 어시스턴트입니다")
        messages += userMessage("안녕하세요!")
        parameters {
            temperature = 0.7
        }
    }
    println(response.aiMessage().text())
}
```

상호작용은 Kotlin의 **코루틴**을 사용하여 비동기적으로 발생합니다:
- `CoroutineScope(Dispatchers.IO).launch`: 네트워크나 파일 I/O와 같은 블로킹 작업에 최적화된 [IO 디스패처](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-dispatchers/-i-o.html)에서 프로세스를 실행합니다. 이는 호출 스레드가 블로킹되는 것을 방지하여 응답성을 보장합니다.
- `model.chat`은 채팅 요청을 구조화하기 위해 빌더 블록을 사용하는 suspend 함수입니다. 이 접근 방식은 보일러플레이트를 줄이고 코드를 더 읽기 쉽고 유지 관리하기 쉽게 만듭니다.

고급 시나리오의 경우, 사용자 정의 `ChatRequestParameters`를 지원하기 위해 타입 안전 빌더 함수는 사용자 정의 빌더를 받습니다:
```kotlin
fun <B : DefaultChatRequestParameters.Builder<*>> parameters(
    builder: B = DefaultChatRequestParameters.builder() as B,
    configurer: ChatRequestParametersBuilder<B>.() -> Unit
)
```
사용 예:
```kotlin
 model.chat {
    messages += systemMessage("당신은 도움이 되는 어시스턴트입니다")
    messages += userMessage("안녕하세요!")
    parameters(OpenAiChatRequestParameters.builder()) {
        temperature = 0.7 // DefaultChatRequestParameters.Builder 속성
        builder.seed(42) // OpenAiChatRequestParameters.Builder 속성
    }
}
```

## 스트리밍 사용 사례

`StreamingChatModel` 확장은 AI 모델이 생성할 때 응답을 점진적으로 처리해야 하는 사용 사례에 기능을 제공합니다. 이는 채팅 인터페이스, 라이브 편집기 또는 토큰별 스트리밍 상호작용이 있는 시스템과 같이 실시간 피드백이 필요한 애플리케이션에서 특히 유용합니다.
Kotlin 코루틴을 사용하여 `chatFlow` 확장 함수는 언어 모델의 스트리밍 응답을 구조화되고 취소 가능한 `Flow` 시퀀스로 변환하여 코루틴 친화적이고 논블로킹 구현을 가능하게 합니다.


다음은 `chatFlow`와의 완전한 상호작용을 구현하는 방법입니다:
```kotlin
val flow = model.chatFlow { // 논스트리밍 시나리오와 유사
    messages += userMessage("스트리밍이 어떻게 작동하는지 설명해 주실 수 있나요?")
    parameters { // ChatRequestParameters
        temperature = 0.7
        maxOutputTokens = 42
    }
}

runBlocking { // 코루틴 컨텍스트에서 실행해야 함
    flow.collect { reply ->
        when (reply) {
            is StreamingChatModelReply.PartialResponse -> {
                print(reply.partialResponse) // 도착하는 대로 출력 스트리밍
            }
            is StreamingChatModelReply.CompleteResponse -> {
                println("\n완료: ${reply.response.aiMessage().text()}")
            }
            is StreamingChatModelReply.Error -> {
                println("오류 발생: ${reply.cause.message}")
            }
        }
    }
}
```

예제로 [이 테스트](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-kotlin/src/test/kotlin/dev/langchain4j/kotlin/model/chat/StreamingChatModelExtensionsKtTest.kt)를 확인해보세요.

## 컴파일러 호환성

Kotlin에서 도구를 정의할 때 [`javaParameters`](https://kotlinlang.org/docs/gradle-compiler-options.html#attributes-specific-to-jvm)를 `true`로 설정하여 메서드 매개변수에 대한 Java 리플렉션을 위한 메타데이터를 보존하도록 Kotlin 컴파일을 구성해야 합니다. 이 설정은 도구 사양에서 올바른 인수 이름을 유지하는 데 필요합니다.

Gradle을 사용할 때 다음 구성으로 이를 달성할 수 있습니다:
```kotlin
kotlin {
    compilerOptions {
        javaParameters = true
    }
}
```
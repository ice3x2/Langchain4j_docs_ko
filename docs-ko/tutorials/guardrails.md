---
sidebar_position: 12
toc_max_heading_level: 5
---

import useBaseUrl from '@docusaurus/useBaseUrl';
import ThemedImage from '@theme/ThemedImage';
import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

# 가드레일

:::note
가드레일은 실험적 기능입니다. 향후 버전에서 API와 동작이 변경될 수 있습니다.
:::

가드레일은 LLM의 입력과 출력을 검증하여 예상대로 작동하는지 확인하는 메커니즘입니다. 가드레일을 사용하여 다음과 같은 작업을 수행할 수 있습니다:
- 사용자 입력이 범위를 벗어나지 않았는지 확인
- LLM 호출 전에 입력이 특정 기준을 충족하는지 확인 (예: [프롬프트 인젝션 공격](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) 방어)
- 출력 형식이 올바른지 확인 (예: 올바른 스키마를 가진 JSON 문서인지)
- LLM 출력이 비즈니스 규칙 및 제약 조건과 일치하는지 확인 (예: 회사 X의 챗봇인 경우 응답에 경쟁사 Y에 대한 언급이 없어야 함)
- 환각 감지

이것들은 단지 예시일 뿐입니다. 가드레일을 사용하여 더 많은 작업을 수행할 수 있습니다.

:::note
가드레일은 [AI 서비스](/tutorials/ai-services)를 사용할 때만 사용할 수 있습니다. `ChatModel`이나 `StreamingChatModel`에는 적용할 수 없는 상위 수준 구조입니다.
:::

<ThemedImage
  alt="가드레일"
  sources={{
    light: useBaseUrl('/img/guardrails-light-bg.png'),
    dark: useBaseUrl('/img/guardrails-dark-bg.png'),
  }}
/>;

이 구현은 원래 [Quarkus LangChain4j 확장](https://docs.quarkiverse.io/quarkus-langchain4j/dev/)에서 개발되어 여기로 백포트되었습니다.

## 가드레일 구현

이상적으로 가드레일 구현은 [단일 책임 원칙](https://en.wikipedia.org/wiki/Single-responsibility_principle)을 따라야 합니다. 즉, 각 가드레일 클래스는 하나의 항목만 검증해야 합니다. 그런 다음 가드레일을 체인으로 연결하여 여러 항목에 대해 방어할 수 있습니다.

체인에서 가드레일의 순서는 중요합니다. 체인에서 실패한 첫 번째 가드레일이 전체 실패를 트리거합니다. 가장 많은 실패를 포착하는 가드레일을 체인 초반에 배치하고, 매우 드물게 실패할 수 있는 더 구체적인 가드레일은 체인 끝부분에 배치하세요.

또한 가드레일 자체가 다른 서비스를 호출하거나 다른 LLM 상호작용을 호출할 수 있다는 점을 염두에 두세요. 이러한 종류의 가드레일에 실행 페널티나 금전적 비용이 관련되어 있다면 이를 고려해야 합니다. 더 비용이 많이 드는 가드레일을 체인 끝부분에 배치하는 것이 좋습니다.

:::note
_비용이 많이 든다_는 용어는 실행하는 데 시간이 걸리거나 금전적 가치가 관련되어 있음을 의미할 수 있습니다.
:::

## 입력 가드레일

입력 가드레일은 LLM이 호출되기 전에 실행되는 함수입니다. 입력 가드레일 실패는 LLM 호출을 방지합니다. 입력 가드레일은 LLM 호출 전의 마지막 단계입니다. [RAG](/tutorials/rag) 작업이 완료된 _이후에_ 호출됩니다.

### 입력 가드레일 구현하기

입력 가드레일은 [`InputGuardrail`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/guardrail/InputGuardrail.java) 인터페이스를 구현하여 만듭니다. `InputGuardrail` 인터페이스는 `validate` 메서드의 두 가지 변형을 가지고 있으며, 적어도 하나는 구현해야 합니다:

```java
InputGuardrailResult validate(UserMessage userMessage);
InputGuardrailResult validate(InputGuardrailRequest params);
```

첫 번째 변형은 간단한 가드레일이나 가드레일이 [`UserMessage`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/data/message/UserMessage.java)에만 액세스해야 할 때 사용됩니다.

두 번째 변형은 채팅 메모리/히스토리, 사용자 메시지 템플릿, 증강 결과 또는 템플릿에 전달된 변수와 같은 더 많은 정보가 필요한 복잡한 가드레일에 사용됩니다. 자세한 내용은 [`InputGuardrailRequest`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/guardrail/InputGuardrailRequest.java)를 참조하세요.

수행할 수 있는 작업의 몇 가지 예:
- 증강 결과에 충분한 문서가 있는지 확인
- 사용자가 같은 질문을 여러 번 묻지 않도록 보장
- 잠재적인 프롬프트 인젝션 공격 완화

입력 가드레일은 작업이 동기식이든 비동기식/스트리밍이든 상관없이 사용할 수 있습니다.

### 입력 가드레일 결과

입력 가드레일은 다음과 같은 결과를 가질 수 있습니다. `InputGuardrail` 인터페이스에는 결과를 제공할 수 있는 헬퍼 메서드가 있습니다:

| 결과                             | `InputGuardrail`의 헬퍼 메서드                 | 설명                                                                                                                                                                |
|:------------------------------------|:--------------------------------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **_성공_**                       | `success()`                                       | - 입력이 유효합니다.<br/> - 체인의 다음 가드레일이 실행됩니다.<br/> - 마지막 가드레일이 통과하면 LLM이 호출됩니다.                                           |
| **_대체 결과와 함께 성공_** | `successWith(String)`                             | **_성공_**과 유사하지만 다음 단계(체인의 다음 가드레일 또는 LLM 호출)로 진행하기 전에 사용자 메시지가 변경됩니다.                           |
| **_실패_**                       | `failure(String)` 또는 `failure(String, Throwable)` | - 입력이 유효하지 않지만 모든 가능한 검증 문제를 축적하기 위해 체인의 다음 가드레일이 계속 실행됩니다.<br/> - LLM이 호출되지 않습니다. |
| **_치명적_**                         | `fatal(String)` 또는 `fatal(String, Throwable)`     | - 입력이 유효하지 않으며 `InputGuardrailException`과 함께 실행이 중단됩니다.<br/> - LLM이 호출되지 않습니다.                                                            |

### 입력 가드레일 선언하기

입력 가드레일을 선언하는 방법은 여러 가지가 있으며, 우선순위 순서대로 나열하면 다음과 같습니다:
1. [`AiServices`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j/src/main/java/dev/langchain4j/service/AiServices.java) 빌더에 직접 설정된 [`InputGuardrail`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/guardrail/InputGuardrail.java) 구현 클래스 이름 또는 인스턴스.
2. 개별 [AI 서비스](/tutorials/ai-services) 메서드에 배치된 [`@InputGuardrails` 어노테이션](https://github.com/langchain4j/langchain4j/blob/main/langchain4j/src/main/java/dev/langchain4j/service/guardrail/InputGuardrails.java).
3. [AI 서비스](/tutorials/ai-services) 클래스에 배치된 [`@InputGuardrails` 어노테이션](https://github.com/langchain4j/langchain4j/blob/main/langchain4j/src/main/java/dev/langchain4j/service/guardrail/InputGuardrails.java).
선언 방법에 관계없이 입력 가드레일은 항상 목록에 나타나는 순서대로 실행됩니다.

#### `AiServices` 빌더

[`AiServices`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j/src/main/java/dev/langchain4j/service/AiServices.java) 빌더에 직접 설정된 [`InputGuardrail`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/guardrail/InputGuardrail.java) 구현 클래스 이름 또는 인스턴스는 가장 높은 우선순위를 가집니다. 즉, 다른 방법으로 선언되더라도 빌더에 직접 선언된 것이 사용됩니다.

```java
public interface Assistant {
    String chat(String question);
    String doSomethingElse(String question);
}

var assistant = AiServices.builder(Assistant.class)
    .chatModel(chatModel)
    .inputGuardrailClasses(FirstInputGuardrail.class, SecondInputGuardrail.class)
    .build();
```

또는

```java
public interface Assistant {
    String chat(String question);
    String doSomethingElse(String question);
}

var assistant = AiServices.builder(Assistant.class)
    .chatModel(chatModel)
    .inputGuardrails(new FirstInputGuardrail(), new SecondInputGuardrail())
    .build();
```

첫 번째 시나리오에서는 `InputGuardrail`을 구현하는 클래스가 전달됩니다. 이러한 클래스의 새 인스턴스는 리플렉션을 사용하여 동적으로 생성됩니다.

:::info
클래스를 인스턴스로 변환하는 방법을 사용자 정의할 수 있습니다. 예를 들어, 의존성 주입을 사용하는 프레임워크(예: [Quarkus](https://quarkus.io) 또는 [Spring](https://spring.io))는 [확장 포인트](#extension-points)를 사용하여 매번 리플렉션을 통해 새 인스턴스를 생성하는 대신 클래스 인스턴스를 관리하는 방법에 따라 인스턴스를 제공할 수 있습니다.
:::

#### 개별 AI 서비스 메서드에 대한 어노테이션

개별 [AI 서비스](/tutorials/ai-services) 메서드에 배치된 [`@InputGuardrails` 어노테이션](https://github.com/langchain4j/langchain4j/blob/main/langchain4j/src/main/java/dev/langchain4j/service/guardrail/InputGuardrails.java)은 다음으로 높은 우선순위를 가집니다.

```java
public interface Assistant {
    @InputGuardrails({ FirstInputGuardrail.class, SecondInputGuardrail.class })
    String chat(String question);

    String doSomethingElse(String question);
}

var assistant = AiServices.create(Assistant.class, chatModel);
```

이 예에서는 `chat` 메서드만 가드레일을 가집니다.
- `chat` 메서드에서 `FirstInputGuardrail`이 먼저 호출됩니다.
- 성공한 경우에만 LLM이 호출됩니다.
- `SecondInputGuardrail`은 `FirstInputGuardrail`이 **_치명적_** 결과를 초래하지 않은 경우에만 호출됩니다.
- `FirstInputGuardrail` 또는 `SecondInputGuardrail`이 사용자 메시지를 다시 작성할 수 있습니다.
- `FirstInputGuardrail`이 사용자 메시지를 다시 작성하면 `SecondInputGuardrail`은 새 사용자 메시지를 입력으로 받습니다.

`doSomethingElse` 메서드에는 가드레일이 없습니다.

#### AI 서비스 클래스에 대한 어노테이션

[AI 서비스](/tutorials/ai-services) 클래스에 배치된 [`@InputGuardrails` 어노테이션](https://github.com/langchain4j/langchain4j/blob/main/langchain4j/src/main/java/dev/langchain4j/service/guardrail/InputGuardrails.java)은 가장 낮은 우선순위를 가집니다.

```java
@InputGuardrails({ FirstInputGuardrail.class, SecondInputGuardrail.class })
public interface Assistant {
    String chat(String question);
    String doSomethingElse(String question);
}

var assistant = AiServices.create(Assistant.class, chatModel);
```

이 예에서는 `chat`과 `doSomethingElse` 메서드 모두 가드레일을 가집니다.
- 이전 예와 마찬가지로 `FirstInputGuardrail`이 먼저 호출됩니다.
- 성공한 경우에만 LLM이 호출됩니다.
- `SecondInputGuardrail`은 `FirstInputGuardrail`이 **_치명적_** 결과를 초래하지 않은 경우에만 호출됩니다.
- `FirstInputGuardrail` 또는 `SecondInputGuardrail`이 사용자 메시지를 다시 작성할 수 있습니다.
- `FirstInputGuardrail`이 사용자 메시지를 다시 작성하면 `SecondInputGuardrail`은 새 사용자 메시지를 입력으로 받습니다.

### 입력 가드레일 단위 테스트

`langchain4j-test` 모듈에는 [AssertJ](https://assertj.github.io/doc/) 기반의 단위 테스트 유틸리티가 있습니다.

<Tabs>
  <TabItem value="maven" label="Maven" default>
    ```xml
    <dependency>
      <groupId>dev.langchain4j</groupId>
      <artifactId>langchain4j-test</artifactId>
      <scope>test</scope>
    </dependency>
    ```
  </TabItem>
  <TabItem value="gradleGroovy" label="Gradle (Groovy)">
    ```groovy
    testImplementation 'dev.langchain4j:langchain4j-test'
    ```
  </TabItem>
  <TabItem value="gradleKotlin" label="Gradle (Kotlin)">
    ```kotlin
    testImplementation("dev.langchain4j:langchain4j-test")
    ```
  </TabItem>
</Tabs>

의존성이 있으면 다음과 같은 검증을 수행할 수 있습니다:

```java
import static dev.langchain4j.test.guardrail.GuardrailAssertions.assertThat;

import dev.langchain4j.data.message.UserMessage;
import dev.langchain4j.guardrail.GuardrailResult.Result;

class Tests {
    MyInputGuardrail inputGuardrail = new MyInputGuardrail();

    @Test
    void test() {
        var userMessage = UserMessage.from("사용자 메시지");
        var result = inputGuardrail.validate(userMessage);

        // 수행할 수 있는 작업의 몇 가지 예시입니다
        assertThat(result)
                .isSuccessful()
                .hasResult(Result.FATAL)
                .hasFailures()
                .hasSingleFailureWithMessage("프롬프트 인젝션이 감지되었습니다")
                .assertSingleFailureSatisfied(failure -> assertThat(failure)...)
                .withFailures().....
    }
}
```

:::info
자세한 내용은 [`GuardrailAssertions`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-test/src/main/java/dev/langchain4j/test/guardrail/GuardrailAssertions.java) 및 [`InputGuardrailResultAssert`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-test/src/main/java/dev/langchain4j/test/guardrail/InputGuardrailResultAssert.java) 클래스를 참조하세요.
:::

## 출력 가드레일

출력 가드레일은 LLM이 출력을 생성한 후에 실행되는 함수입니다. 출력 가드레일 실패는 [재시도](#retry) 또는 [재프롬프트](#reprompt)와 같은 더 고급 시나리오를 허용하여 응답을 개선하는 데 도움을 줍니다. 함수/도구 호출을 포함한 모든 다른 작업이 완료된 _이후에_ 호출됩니다.

### 출력 가드레일 구현하기

입력 가드레일과 마찬가지로 출력 가드레일은 [`OutputGuardrail`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/guardrail/OutputGuardrail.java) 인터페이스를 구현하여 만듭니다. `OutputGuardrail` 인터페이스는 `validate` 메서드의 두 가지 변형을 가지고 있으며, 적어도 하나는 구현해야 합니다:

```java
OutputGuardrailResult validate(AiMessage responseFromLLM);
OutputGuardrailResult validate(OutputGuardrailRequest params);
```

첫 번째 변형은 간단한 가드레일이나 가드레일이 결과 [`AiMessage`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/data/message/AiMessage.java)에만 액세스해야 할 때 사용됩니다.

두 번째 변형은 전체 채팅 응답, 채팅 메모리/히스토리, 사용자 메시지 템플릿 또는 템플릿에 전달된 변수와 같은 더 많은 정보가 필요한 복잡한 가드레일에 사용됩니다. 자세한 내용은 [`OutputGuardrailRequest`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/guardrail/OutputGuardrailRequest.java)를 참조하세요.

수행할 수 있는 작업의 몇 가지 예:
- 출력 형식이 올바른지 확인 (예: 올바른 스키마를 가진 JSON 문서인지)
- LLM 환각 감지
- LLM 응답에 특정 정보가 포함되어 있는지 검증

### 출력 가드레일 결과

출력 가드레일은 다음과 같은 결과를 가질 수 있습니다. `OutputGuardrail` 인터페이스에는 결과를 제공할 수 있는 헬퍼 메서드가 있습니다:

| 결과                    | `OutputGuardrail`의 헬퍼 메서드                                  | 설명                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|:---------------------------|:--------------------------------------------------------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **_성공_**              | `success()`                                                         | - 출력이 유효합니다.<br/> - 체인의 다음 가드레일이 실행됩니다. 마지막 가드레일이 통과하면 출력이 호출자에게 반환됩니다.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| **_다시 작성하여 성공_** | `successWith(String)` 또는 `successWith(String, Object)`              | -**_성공_**과 유사하지만 출력이 원래 형태로는 유효하지 않고 유효하게 만들기 위해 다시 작성되었습니다.<br/> - 다음 가드레일이 다시 작성된 출력에 대해 실행됩니다. 마지막 가드레일이 통과하면 출력이 호출자에게 반환됩니다.                                                                                                                                                                                                                                                                                                                                                                                                          |
| **_실패_**              | `failure(String)` 또는 `failure(String, Throwable)`                   | - 출력이 유효하지 않지만 모든 가능한 검증 문제를 축적하기 위해 체인의 다음 가드레일이 계속 실행됩니다.<br/> - 검증 실패는 `OutputGuardrailException`으로 사용자에게 반환됩니다.                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| **_치명적_**                | `fatal(String)` 또는 `fatal(String, Throwable)`                       | 출력이 유효하지 않으며 실행이 중단되고 `OutputGuardrailException`이 호출자에게 throw됩니다.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| **_재시도와 함께 치명적_**     | `retry(String)` 또는 `retry(String, Throwable)`                       | - **_치명적_**과 유사하지만 원래 호출과 동일한 프롬프트와 채팅 히스토리로 LLM이 다시 호출됩니다.<br/> - [설정 가능한 재시도 횟수](#configuration) 후에도 실패가 지속되면 실행이 중단되고 `OutputGuardrailException`이 호출자에게 throw됩니다.<br/> - 재시도 후에 가드레일이 통과하면 전체 가드레일 체인이 처음부터 다시 실행됩니다.                                                                                                                                                                                                                                                                        |
| **_재프롬프트와 함께 치명적_**  | `reprompt(String, String)` 또는 `reprompt(String, Throwable, String)` | - **_재시도와 함께 치명적_**과 유사하지만 가드레일이 제공한 새로운 프롬프트로 LLM이 다시 호출됩니다.<br/> - 이 상황에서 가드레일은 이전 사용자 메시지에 추가할 추가 메시지를 제공한 다음 새 사용자 메시지와 원래 채팅 히스토리로 LLM에 새 요청을 보냅니다.<br/> - [설정 가능한 재시도 횟수](#configuration) 후에도 실패가 지속되면 실행이 중단되고 `OutputGuardrailException`이 호출자에게 throw됩니다.<br/> - 재프롬프트 후에 가드레일이 통과하면 전체 가드레일 체인이 처음부터 다시 실행됩니다. |

### 출력 가드레일 선언하기

출력 가드레일을 선언하는 방법은 여러 가지가 있으며, 우선순위 순서대로 나열하면 다음과 같습니다:
1. [`AiServices`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j/src/main/java/dev/langchain4j/service/AiServices.java) 빌더에 직접 설정된 [`OutputGuardrail`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/guardrail/OutputGuardrail.java) 구현 클래스 이름 또는 인스턴스.
2. 개별 [AI 서비스](/tutorials/ai-services) 메서드에 배치된 [`@OutputGuardrails` 어노테이션](https://github.com/langchain4j/langchain4j/blob/main/langchain4j/src/main/java/dev/langchain4j/service/guardrail/OutputGuardrails.java).
3. [AI 서비스](/tutorials/ai-services) 클래스에 배치된 [`@OutputGuardrails` 어노테이션](https://github.com/langchain4j/langchain4j/blob/main/langchain4j/src/main/java/dev/langchain4j/service/guardrail/OutputGuardrails.java).

선언 방법에 관계없이 출력 가드레일은 항상 목록에 나타나는 순서대로 실행됩니다.

#### `AiServices` 빌더

[`AiServices`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j/src/main/java/dev/langchain4j/service/AiServices.java) 빌더에 직접 설정된 [`OutputGuardrail`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/guardrail/OutputGuardrail.java) 구현 클래스 이름 또는 인스턴스는 가장 높은 우선순위를 가집니다. 즉, 다른 방법으로 선언되더라도 빌더에 선언된 것이 사용됩니다.

```java
public interface Assistant {
    String chat(String question);
    String doSomethingElse(String question);
}

var assistant = AiServices.builder(Assistant.class)
    .chatModel(chatModel)
    .outputGuardrailClasses(FirstOutputGuardrail.class, SecondOutputGuardrail.class)
    .build();
```

또는

```java
public interface Assistant {
    String chat(String question);
    String doSomethingElse(String question);
}

var assistant = AiServices.builder(Assistant.class)
    .chatModel(chatModel)
    .outputGuardrails(new FirstOutputGuardrail(), new SecondOutputGuardrail())
    .build();
```

첫 번째 시나리오에서는 `OutputGuardrail`을 구현하는 클래스가 전달됩니다. 이러한 클래스의 새 인스턴스는 리플렉션을 사용하여 동적으로 생성됩니다.

:::info
클래스를 인스턴스로 변환하는 방법을 사용자 정의할 수 있습니다. 예를 들어, 의존성 주입을 사용하는 프레임워크(예: [Quarkus](https://quarkus.io) 또는 [Spring](https://spring.io))는 [확장 포인트](#extension-points)를 사용하여 매번 리플렉션을 통해 새 인스턴스를 생성하는 대신 클래스 인스턴스를 관리하는 방법에 따라 인스턴스를 제공할 수 있습니다.
:::

#### 개별 AI 서비스 메서드에 대한 어노테이션

개별 [AI 서비스](/tutorials/ai-services) 메서드에 배치된 [`@OutputGuardrails` 어노테이션](https://github.com/langchain4j/langchain4j/blob/main/langchain4j/src/main/java/dev/langchain4j/service/guardrail/OutputGuardrails.java)은 다음으로 높은 우선순위를 가집니다.

```java
public interface Assistant {
    @OutputGuardrails({ FirstOutputGuardrail.class, SecondOutputGuardrail.class })
    String chat(String question);

    String doSomethingElse(String question);
}

var assistant = AiServices.create(Assistant.class, chatModel);
```

이 예에서는 `chat` 메서드만 가드레일을 가집니다.
- `chat` 메서드에서 `FirstOutputGuardrail`이 먼저 호출됩니다.
- 성공한 경우에만 결과가 호출자에게 반환됩니다. `SecondOutputGuardrail`은 `FirstOutputGuardrail`이 **_치명적_**, **_재시도와 함께 치명적_**, 또는 **_재프롬프트와 함께 치명적_** 결과를 초래하지 않은 경우에만 호출됩니다.
- `SecondOutputGuardrail`은 `FirstOutputGuardrail`의 출력을 받습니다.
- `SecondOutputGuardrail`이 재시도 또는 재프롬프트 후에 성공하면 `FirstOutputGuardrail`과 `SecondOutputGuardrail` 모두 다시 실행됩니다.

`doSomethingElse` 메서드에는 가드레일이 없습니다.

#### AI 서비스 클래스에 대한 어노테이션

[AI 서비스](/tutorials/ai-services) 클래스에 배치된 [`@OutputGuardrails` 어노테이션](https://github.com/langchain4j/langchain4j/blob/main/langchain4j/src/main/java/dev/langchain4j/service/guardrail/OutputGuardrails.java)은 가장 낮은 우선순위를 가집니다.

```java
@OutputGuardrails({ FirstOutputGuardrail.class, SecondOutputGuardrail.class })
public interface Assistant {
    String chat(String question);
    String doSomethingElse(String question);
}

var assistant = AiServices.create(Assistant.class, chatModel);
```

이 예에서는 `chat`과 `doSomethingElse` 메서드 모두 가드레일을 가집니다.
- 이전 예와 마찬가지로 `FirstOutputGuardrail`이 먼저 호출됩니다.
- 성공한 경우에만 결과가 호출자에게 반환됩니다. `SecondOutputGuardrail`은 `FirstOutputGuardrail`이 **_치명적_**, **_재시도와 함께 치명적_**, 또는 **_재프롬프트와 함께 치명적_** 결과를 초래하지 않은 경우에만 호출됩니다.
- `SecondOutputGuardrail`은 `FirstOutputGuardrail`의 출력을 받습니다.
- `SecondOutputGuardrail`이 재시도 또는 재프롬프트 후에 성공하면 `FirstOutputGuardrail`과 `SecondOutputGuardrail` 모두 다시 실행됩니다.

#### 설정

출력 가드레일에는 다음과 같은 추가 설정을 제공할 수 있습니다:

| 설정 | 설명                                                                                                                                                |
|:--------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| `maxRetries`  | - 재시도 또는 재프롬프트를 수행할 때 출력 가드레일의 최대 재시도 횟수.<br/> - 기본값은 `2`입니다.<br/> - 재시도를 비활성화하려면 `0`으로 설정하세요. |

##### 개별 AI 서비스 메서드에 대한 어노테이션

```java
public interface MethodLevelAssistant {
    @OutputGuardrails(
            value = { FirstOutputGuardrail.class, SecondOutputGuardrail.class },
            maxRetries = 10
    )
    String chat(String question);
}

var assistant = AiServices.create(MethodLevelAssistant.class, chatModel);
```

##### AI 서비스 클래스에 대한 어노테이션

```java
@OutputGuardrails(
        value = { FirstOutputGuardrail.class, SecondOutputGuardrail.class },
        maxRetries = 10
)
public interface ClassLevelAssistant {
    String chat(String question);
}

var assistant = AiServices.create(ClassLevelAssistant.class, chatModel);
```

##### `AiServices` 빌더

```java
public interface Assistant {
    String chat(String message);
}

var outputGuardrailsConfig = OutputGuardrailsConfig.builder()
        .maxRetries(10)
        .build();

var assistant = AiServices.builder(Assistant.class)
        .chatModel(chatModel)
        .outputGuardrailsConfig(outputGuardrailsConfig)
        .outputGuardrailClasss(FirstOutputGuardrail.class, SecondOutputGuardrail.class)
        .build();
```

### 스트리밍 응답에 대한 출력 가드레일

출력 가드레일은 스트리밍 응답이 있는 작업에도 작동합니다:

```java
public interface StreamingAssistant {
    @OutputGuardrails({ FirstOutputGuardrail.class, SecondOutputGuardrail.class })
    TokenStream streamingChat(String message);
}
```

이 시나리오에서 출력 가드레일은 전체 스트림이 완료된 후, 더 구체적으로는 `TokenStream.onCompleteResponse`가 호출될 때 실행됩니다. `onPartialResponse`는 버퍼링되어 가드레일이 성공한 후에 재생됩니다.

체인에서 **_재시도_** 또는 **_재프롬프트_**가 결국 성공하는 상황에서는 전체 체인이 _동기적으로_ 다시 실행됩니다. 각 가드레일은 원래 순서대로 차례대로 다시 실행됩니다. 체인이 완료되면 결과가 `TokenStream.onCompleteResponse`로 전달됩니다.

### 기본 제공 출력 가드레일

LangChain4j에서 출력 가드레일의 구현을 제공하는 몇 가지 일반적인 사용 사례가 있습니다:

| 가드레일 클래스                                                                                                                                                                   | 설명                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`JsonExtractorOutputGuardrail`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/guardrail/JsonExtractorOutputGuardrail.java) | 응답이 JSON에서 특정 유형의 객체로 성공적으로 역직렬화될 수 있는지 확인하는 출력 가드레일입니다.<br/> - [Jackson ObjectMapper](https://github.com/FasterXML/jackson-databind)를 사용하여 객체를 역직렬화하려고 시도합니다.<br/> - 응답을 예상 객체 유형으로 역직렬화할 수 없는 경우 LLM이 재프롬프트됩니다.<br/> - 그대로 사용하거나 확장하여 사용자 정의할 수 있습니다 (동작을 사용자 정의하기 위해 재정의할 수 있는 여러 `protected` 메서드가 있습니다). |

### 출력 가드레일 단위 테스트

`langchain4j-test` 모듈에는 [AssertJ](https://assertj.github.io/doc/) 기반의 단위 테스트 유틸리티가 있습니다.

<Tabs>
  <TabItem value="maven" label="Maven" default>
    ```xml
    <dependency>
      <groupId>dev.langchain4j</groupId>
      <artifactId>langchain4j-test</artifactId>
      <scope>test</scope>
    </dependency>
    ```
  </TabItem>
  <TabItem value="gradleGroovy" label="Gradle (Groovy)">
    ```groovy
    testImplementation 'dev.langchain4j:langchain4j-test'
    ```
  </TabItem>
  <TabItem value="gradleKotlin" label="Gradle (Kotlin)">
    ```kotlin
    testImplementation("dev.langchain4j:langchain4j-test")
    ```
  </TabItem>
</Tabs>

의존성이 있으면 다음과 같은 검증을 수행할 수 있습니다:

```java
import static dev.langchain4j.test.guardrail.GuardrailAssertions.assertThat;

import dev.langchain4j.data.message.AiMessage;
import dev.langchain4j.guardrail.GuardrailResult.Result;

class Tests {
    MyOutputGuardrail outputGuardrail = new MyOutputGuardrail();

    @Test
    void test() {
        var aiMessage = AiMessage.from("일부 출력");
        var result = outputGuardrail.validate(aiMessage);

        // 수행할 수 있는 작업의 몇 가지 예시입니다
        assertThat(result)
                .isSuccessful()
                .hasResult(Result.FATAL)
                .hasFailures()
                .hasSingleFailureWithMessage("환각이 감지되었습니다!")
                .hasSingleFailureWithMessageAndReprompt("환각이 감지되었습니다!", "LLM이 환각하지 않도록 해주세요!")
                .assertSingleFailureSatisfied(failure -> assertThat(failure)...)
                .withFailures().....
    }
}
```

:::info
자세한 내용은 [`GuardrailAssertions`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-test/src/main/java/dev/langchain4j/test/guardrail/GuardrailAssertions.java) 및 [`OutputGuardrailResultAssert`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-test/src/main/java/dev/langchain4j/test/guardrail/OutputGuardrailResultAssert.java) 클래스를 참조하세요.
:::

## 혼합 및 매칭

입력 및 출력 가드레일을 원하는 대로 혼합하고 매칭할 수 있습니다!

```java
public class MyObjectJsonOutputGuardrail extends JsonExtractorOutputGuardrail<MyObject> {
    public MyObjectJsonOutputGuardrail() {
        super(MyObject.class);
    }
}

@InputGuardrails({ FirstInputGuardrail.class, SecondInputGuardrail.class })
@OutputGuardrails(value = SomeOutputGuardrail.class, maxRetries = 5)
public interface Assistant {
    String chat(String message);

    @InputGuardrails(PromptInjectionGuardrail.class)
    @OutputGuardrails(MyObjectJsonOutputGuardrail.class)
    MyObject chatAndReturnJson(String message);
}

var outputGuardrailsConfig = OutputGuardrailsConfig.builder()
        .maxRetries(10)
        .build();

var assistant = AiServices.builder(Assistant.class)
        .chatModel(chatModel)
        .inputGuardrails(new AnotherInputGuardrail())
        .outputGuardrailsConfig(outputGuardrailsConfig)
        .build();
```

이 예에서 `Assistant`의 모든 메서드는 `AiServices` 빌더에 설정되었기 때문에 단일 입력 가드레일 `AnotherInputGuardrail`을 가집니다. 또한 모든 출력 가드레일은 설정이 `AiServices` 빌더에 설정되었기 때문에 `maxRetries` 값이 `10`입니다.

`chat` 메서드는 `maxRetries` 값이 `10`인 단일 출력 가드레일 `SomeOutputGuardrail`을 가집니다.

`chatAndReturnJson` 메서드는 `maxRetries` 값이 `10`인 단일 출력 가드레일 `MyObjectJsonOutputGuardrail`을 가집니다.

## 확장 포인트

가드레일 시스템은 다른 다운스트림 프레임워크(예: [Quarkus](https://quarkus.io) 또는 [Spring Boot](https://spring.io/projects/spring-boot))에서 확장하고 재사용할 수 있도록 구성 가능한 방식으로 구축되었습니다. 이 섹션에서는 제공되는 일부 확장 포인트 또는 "훅"에 대해 설명합니다.

이러한 모든 확장 포인트는 [Java 서비스 제공자 인터페이스(Java SPI)](https://www.baeldung.com/java-spi)를 활용합니다.

| 확장 포인트 인터페이스                                                                                                                                                                                    | 목적                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`ClassInstanceFactory`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/spi/classloading/ClassInstanceFactory.java)                                     | 클래스의 인스턴스를 제공합니다.<br/> - 인스턴스 생성/검색을 다른 수단에 위임하기 위한 것입니다.<br/> - 제공되지 않으면 리플렉션을 사용하여 기본 생성자로 인스턴스를 생성합니다.<br/> - 다른 프레임워크(예: Quarkus 또는 Spring)는 자체 빈 컨테이너를 사용하여 클래스의 인스턴스를 제공할 수 있습니다. 이러한 프레임워크는 구현을 제공합니다.<br/> - Quarkus 구현은 [`CDIClassInstanceFactory`](https://github.com/langchain4j/langchain4j/blob/main/integration-tests/integration-tests-class-instance-loader/integration-tests-class-instance-loader-quarkus/src/main/java/com/example/CDIClassInstanceFactory.java)와 같을 수 있습니다.<br/> - Spring 구현은 [`ApplicationContextClassInstanceFactory`](https://github.com/langchain4j/langchain4j/blob/main/integration-tests/integration-tests-class-instance-loader/integration-tests-class-instance-loader-spring/src/main/java/com/example/classes/ApplicationContextClassInstanceFactory.java)와 같을 수 있습니다. |
| [`ClassMetadataProviderFactory`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/spi/classloading/ClassMetadataProviderFactory.java)                     | 클래스 메타데이터에 대한 액세스를 제공합니다.<br/> - `AiService` 인터페이스의 메서드를 스캔하고 `@InputGuardrails`/`@OutputGuardrails` 어노테이션을 찾아 처리하는 데 사용됩니다.<br/> - [`ReflectionBasedClassMetadataProviderFactory`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j/src/main/java/dev/langchain4j/classloading/ReflectionBasedClassMetadataProviderFactory.java)는 다른 것이 발견되지 않으면 기본 구현이며 리플렉션을 사용하여 클래스 메타데이터를 제공합니다.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
 | [`GuardrailServiceBuilderFactory`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j/src/main/java/dev/langchain4j/service/guardrail/spi/GuardrailServiceBuilderFactory.java)                 | [`GuardrailService`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j/src/main/java/dev/langchain4j/service/guardrail/GuardrailService.java) 인스턴스를 구축하기 위한 빌더 인스턴스를 제공합니다. 애플리케이션이나 프레임워크가 `GuardrailService` 인스턴스를 구축하는 방법을 사용자 정의해야 하는 경우 이를 구현합니다.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
 | [`InputGuardrailsConfigBuilderFactory`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/spi/guardrail/config/InputGuardrailsConfigBuilderFactory.java)   | - 기본 [`InputGuardrailsConfigBuilder`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/guardrail/config/InputGuardrailsConfigBuilder.java)를 재정의하거나 확장하기 위한 SPI<br/> - 다른 프레임워크는 입력 가드레일에 대한 추가 구성이 있는 자체 구현을 제공할 수 있습니다.<br/> - 다른 프레임워크가 다른 메커니즘(예: 프로퍼티 파일)을 통해 입력 가드레일 구성을 구동할 수 있도록 합니다.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [`OutputGuardrailsConfigBuilderFactory`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/spi/guardrail/config/OutputGuardrailsConfigBuilderFactory.java) | - 기본 [`OutputGuardrailsConfigBuilder`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/guardrail/config/OutputGuardrailsConfigBuilder.java)를 재정의하거나 확장하기 위한 SPI<br/> - 다른 프레임워크는 출력 가드레일에 대한 추가 구성이 있는 자체 구현을 제공할 수 있습니다.<br/> - 다른 프레임워크가 다른 메커니즘(예: 프로퍼티 파일)을 통해 출력 가드레일 구성을 구동할 수 있도록 합니다.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| [`InputGuardrailExecutorBuilderFactory`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/spi/guardrail/InputGuardrailExecutorBuilderFactory.java)        | - [`InputGuardrailExecutor`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/guardrail/InputGuardrailExecutor.java) 인스턴스를 구축하는 역할을 하는 기본 `InputGuardrailExecutorBuilder`를 재정의하거나 확장하기 위한 SPI.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| [`OutputGuardrailExecutorBuilderFactory`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/spi/guardrail/OutputGuardrailExecutorBuilderFactory.java)      | - [`OutputGuardrailExecutor`](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-core/src/main/java/dev/langchain4j/guardrail/OutputGuardrailExecutor.java) 인스턴스를 구축하는 역할을 하는 기본 `OutputGuardrailExecutorBuilder`를 재정의하거나 확장하기 위한 SPI.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |


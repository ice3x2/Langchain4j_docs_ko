---
sidebar_position: 11
---

# Jlama
[Jlama 프로젝트](https://github.com/tjake/Jlama)

## 프로젝트 설정

프로젝트에 langchain4j를 설치하려면 다음 의존성을 추가하세요:

Maven 프로젝트 `pom.xml`의 경우

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j</artifactId>
    <version>1.6.0</version>
</dependency>

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-jlama</artifactId>
    <version>1.6.0-beta12</version>
</dependency>

<dependency>
    <groupId>com.github.tjake</groupId>
    <artifactId>jlama-native</artifactId>
    <!-- 더 빠른 추론을 위해. linux-x86_64, macos-x86_64/aarch_64, windows-x86_64 지원
       os와 arch를 감지하려면 https://github.com/trustin/os-maven-plugin을 사용하세요 -->
    <classifier>${os.detected.name}-${os.detected.arch}</classifier>
    <version>${jlama.version}</version> <!-- langchain4j-jlama pom에서 버전 가져오기 -->
</dependency>

```

Gradle 프로젝트 `build.gradle`의 경우

```groovy
implementation 'dev.langchain4j:langchain4j:1.6.0'
implementation 'dev.langchain4j:langchain4j-jlama:1.6.0-beta12'
```

### 모델 선택
[HuggingFace](https://huggingface.co/models?library=safetensors&sort=trending)의 대부분의 safetensor 모델을 사용할 수 있으며 `owner/model-name` 형식으로 지정할 수 있습니다.
Jlama는 http://huggingface.co/tjake에 사전 양자화된 인기 모델 목록을 유지합니다

다음 아키텍처를 사용하는 모델이 지원됩니다:
- Gemma 모델
- Llama 모델
- Mistral 모델
- Mixtral 모델
- GPT-2 모델
- BERT 모델

## 채팅 완성
채팅 모델을 사용하면 대화 데이터로 파인 튜닝된 모델로 사람과 같은 응답을 생성할 수 있습니다.

### 동기식
클래스를 만들고 다음 코드를 추가하세요.

```java
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.jlama.JlamaChatModel;

public class HelloWorld {
    public static void main(String[] args) {
        ChatModel model = JlamaChatModel.builder()
                .modelName("tjake/TinyLlama-1.1B-Chat-v1.0-Jlama-Q4")
                .build();

        String response = model.chat("'Hello World'라고 말해주세요");
        System.out.println(response);
    }
}
```
프로그램을 실행하면 다음과 유사한 출력이 생성됩니다

```plaintext
Hello World! 오늘 무엇을 도와드릴까요?
```

### 스트리밍
클래스를 만들고 다음 코드를 추가하세요.

```java
import dev.langchain4j.data.message.AiMessage;
import dev.langchain4j.model.chat.response.StreamingChatResponseHandler;
import dev.langchain4j.model.jlama.JlamaStreamingChatModel;
import dev.langchain4j.model.output.Response;

import java.util.concurrent.CompletableFuture;

public class HelloWorld {
    public static void main(String[] args) {
        StreamingChatModel model = JlamaStreamingChatModel.builder()
                .modelName("tjake/TinyLlama-1.1B-Chat-v1.0-Jlama-Q4")
                .build();

        CompletableFuture<ChatResponse> futureResponse = new CompletableFuture<>();         
        model.chat("Java에 대한 농담을 들려주세요", new StreamingChatResponseHandler() {

            @Override
            public void onPartialResponse(String partialResponse) {
                System.out.print(partialResponse);
            }

            @Override
            public void onCompleteResponse(ChatResponse completeResponse) {
                futureResponse.complete(completeResponse);
            }

            @Override
            public void onError(Throwable error) {
                futureResponse.completeExceptionally(error);
            }    
        });

        futureResponse.join();
    }
}
```
LLM에서 생성되는 각 텍스트 청크(토큰)를 `onPartialResponse` 메서드로 받게 됩니다.

아래 출력이 실시간으로 스트리밍되는 것을 볼 수 있습니다.

```plaintext
"Java 개발자들은 왜 안경을 쓸까요? C#을 볼 수 없기 때문이죠"
```

물론 [모델 매개변수 설정](/tutorials/model-parameters)과 [채팅 메모리](/tutorials/chat-memory) 같은 다른 기능과 Jlama 채팅 완성을 결합하여 더 정확한 응답을 얻을 수 있습니다.

[채팅 메모리](/tutorials/chat-memory)에서는 채팅 기록을 전달하여 LLM이 이전에 무엇이 언급되었는지 알 수 있도록 하는 방법을 배웁니다. 이 간단한 예제처럼 채팅 기록을 전달하지 않으면 LLM은 이전에 무엇이 언급되었는지 알지 못하므로 두 번째 질문('내가 방금 무엇을 물어봤나요?')에 올바르게 대답할 수 없습니다.

타임아웃, 모델 타입, 모델 매개변수 등 많은 매개변수가 백그라운드에서 설정됩니다.
[모델 매개변수 설정](/tutorials/model-parameters)에서는 이러한 매개변수를 명시적으로 설정하는 방법을 배웁니다.


Jlama에는 설정할 수 있는 몇 가지 특별한 모델 매개변수가 있습니다

 - `modelCachePath` 매개변수: 다운로드된 모델을 캐시할 디렉토리 경로를 지정할 수 있습니다. 기본값은 `~/.jlama`입니다.
 - `workingDirectory` 매개변수: 주어진 모델 인스턴스에 대해 디스크에 지속적인 ChatMemory를 유지할 수 있습니다. 이는 Chat Memory를 사용하는 것보다 빠릅니다.
 - `quantizeModelAtRuntime` 매개변수: 런타임에 모델을 양자화합니다. 현재 양자화는 항상 Q4입니다. jlama 프로젝트 도구를 사용하여 모델을 미리 양자화할 수도 있습니다 (자세한 내용은 [Jlama 프로젝트](https://github.com/tjake/jlama) 참조).

### 함수 호출
Jlama는 함수 호출을 지원하는 모델(Mistral, Llama-3.1 등)에 대해 함수 호출을 지원합니다.
[Jlama 예제](https://github.com/langchain4j/langchain4j-examples/tree/main/jlama-examples) 참조

### JSON 모드
Jlama는 (아직) JSON 모드를 지원하지 않습니다. 하지만 언제든지 모델에게 JSON을 반환하도록 정중히 요청할 수 있습니다.

## 예제

- [Jlama 예제](https://github.com/langchain4j/langchain4j-examples/tree/main/jlama-examples)

---
sidebar_position: 21
---

# Oracle Cloud Infrastructure GenAI

[Generative AI Service](https://www.oracle.com/artificial-intelligence/generative-ai/generative-ai-service)는
Cohere와 Meta의 사전 훈련된 기초 모델에 대한 액세스를 제공합니다.
AI 모델 가용성은 [여기](https://docs.public.oneportal.content.oci.oraclecloud.com/en-us/iaas/Content/generative-ai/pretrained-models.htm)에서 확인하세요.

전용 AI 클러스터를 사용하면 프라이빗 전용 GPU에서 기초 모델을 호스팅할 수 있습니다. 이러한 클러스터는 프로덕션 사용 사례에 필요한 안정적이고 높은 처리량의 성능을 제공하며, 호스팅 및 파인튜닝 워크로드를 지원할 수 있습니다.



## Maven 의존성

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-community-oci-genai</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```

추가적으로 OCI SDK용 HTTP 클라이언트를 선택해야 합니다. 기본적으로 Jersey 3 기반 버전을 사용하세요:
```xml
<dependency>
    <groupId>com.oracle.oci.sdk</groupId>
    <artifactId>oci-java-sdk-common-httpclient-jersey3</artifactId>
    <version>${oci-sdk.version}</version>
</dependency>
```

**Java EE/Jakarta EE 8 또는 이전** 런타임을 사용하는 경우, Jersey 2 기반 버전을 사용하세요:
```xml
<dependency>
    <groupId>com.oracle.oci.sdk</groupId>
    <artifactId>oci-java-sdk-common-httpclient-jersey</artifactId>
    <version>${oci-sdk.version}</version>
</dependency>
```

더 많은 정보는 [OCI SDK 문서](https://docs.oracle.com/en-us/iaas/Content/API/SDKDocs/javasdk3.htm#javasdk3__HTTP-client-libraries)에서 확인할 수 있습니다.


## API
패키지 `dev.langchain4j.community.model.oracle.oci.genai`

구성이 다르기 때문에 API는 Cohere와 Meta 모델로 분리되어 있습니다.

Meta 모델:
* `OciGenAiChatModel` - 모든 OCI GenAI 일반 채팅 모델용(llama)
* `OciGenAiStreamingChatModel` - OCI GenAI 일반 채팅 모델을 위한 스트리밍 API

Cohere 모델:
* `OciGenAiCohereChatModel` - 모든 OCI GenAI Cohere 채팅 모델용
* `OciGenAiCohereStreamingChatModel` - OCI GenAI Cohere 채팅 모델을 위한 스트리밍 API


## 예제

도구 호출을 사용한 동기식 Cohere 채팅 모델 사용 예제:
```java
var model = OciGenAiCohereChatModel.builder()
      .modelName("cohere.command-r-08-2024")
      .compartmentId("ocid1.tenancy.oc1..aa....")
      .authProvider(new ConfigFileAuthenticationDetailsProvider("DEFAULT"))
      .maxTokens(600)
      .temperature(0.2)
      .topP(0.75)
      .build();

Assistant assistant = AiServices.builder(Assistant.class)
        .chatModel(model)
        .tools(new Calculator())
        .chatMemory(MessageWindowChatMemory.withMaxMessages(10))
        .build();

String answer = assistant.chat("16의 제곱근을 계산하세요");
```

스트리밍 Meta 채팅 모델 사용 예제:
```java
var model = OciGenAiStreamingChatModel.builder()
                .modelName("meta.llama-3.3-70b-instruct")
                .compartmentId("ocid1.tenancy.oc1..aa....")
                .authProvider(new ConfigFileAuthenticationDetailsProvider("DEFAULT"))
                .build();

CompletableFuture<ChatResponse> futureResponse = new CompletableFuture<>();

model.doChat(ChatRequest.builder()
        .messages(UserMessage.from("Java에 대한 농담을 하나 해주세요"))
        .build(),
new StreamingChatResponseHandler() {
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
```

# Model Context Protocol (MCP)

LangChain4j는 도구를 제공하고 실행할 수 있는 MCP 호환 서버와 통신하기 위해 Model Context Protocol (MCP)을 지원합니다. 프로토콜에 대한 일반적인 정보는 [MCP 웹사이트](https://modelcontextprotocol.io/)에서 확인할 수 있습니다.

프로토콜은 두 가지 유형의 전송을 지정하며, 둘 다 지원됩니다:

- [Streamable HTTP](https://modelcontextprotocol.io/specification/2025-06-18/basic/transports#streamable-http):
  클라이언트가 HTTP 요청을 보내고 서버가 일반 응답으로 응답하거나 시간이 지남에 따라 여러 응답을 보내야 하는 경우 SSE 스트림을 엽니다.
- [stdio](https://modelcontextprotocol.io/specification/2025-06-18/basic/transports#stdio): 클라이언트가 MCP 서버를 로컬 하위 프로세스로 실행하고 표준 입력/출력을 통해 직접 통신할 수 있습니다.

LangChain4j는 또한 레거시 [HTTP/SSE 전송](https://modelcontextprotocol.io/specification/2024-11-05/basic/transports#http-with-sse)을 지원하지만, 이는 더 이상 사용되지 않으며 향후 제거될 예정입니다.

채팅 모델이나 AI 서비스가 MCP 서버에서 제공하는 도구를 실행하도록 하려면 MCP 도구 제공자의 인스턴스를 만들어야 합니다.

## MCP 도구 제공자 생성하기

### MCP 전송

먼저 MCP 전송의 인스턴스가 필요합니다.

stdio의 경우 - 이 예제는 NPM 패키지에서 서버를 하위 프로세스로 시작하는 방법을 보여줍니다:

```java
McpTransport transport = new StdioMcpTransport.Builder()
    .command(List.of("/usr/bin/npm", "exec", "@modelcontextprotocol/server-everything@0.6.2"))
    .logEvents(true) // 로그에서 트래픽을 보려는 경우에만
    .build();
```

Streamable HTTP 전송의 경우 서버의 `POST` 엔드포인트에 대한 URL을 제공해야 합니다:

```java
McpTransport transport = new StreamableHttpMcpTransport.Builder()
        .url("http://localhost:3001/mcp")
        .logRequests(true) // 로그에서 트래픽을 보려는 경우
        .logResponses(true)
        .build();
```

**_참고:_** Streamable HTTP 전송은 현재 전역 SSE 스트림을 생성하지 않습니다 ([사양](https://modelcontextprotocol.io/specification/2025-06-18/basic/transports#listening-for-messages-from-the-server)에 설명된 대로).
MCP 서버 구현에 따라 서버 시작 요청 및 알림이 필요한 기능이 작동할 수도 있고 작동하지 않을 수도 있습니다.
서버가 클라이언트 시작 작업을 위해 생성된 SSE 스트림을 통해 요청과 알림을 피기백하는 경우 이는 작동합니다.

레거시 HTTP 전송의 경우 두 개의 URL이 있습니다. 하나는 SSE 채널 시작용이고 다른 하나는 `POST`를 통해 명령을 제출하기 위한 것입니다.
후자는 서버에 의해 동적으로 제공되며 전자는 `sseUrl` 메서드를 사용하여 지정해야 합니다:

```java
McpTransport transport = new HttpMcpTransport.Builder()
    .sseUrl("http://localhost:3001/sse")
    .logRequests(true) // 로그에서 트래픽을 보려는 경우
    .logResponses(true)
    .build();
```

### MCP 클라이언트

전송에서 MCP 클라이언트를 생성하려면:

```java
McpClient mcpClient = new DefaultMcpClient.Builder()
    .key("MyMCPClient")
    .transport(transport)
    .build();
```

클라이언트 키는 선택 사항이지만 특히 여러 MCP 클라이언트가 있고 이들을 구별해야 하는 경우 설정하는 것이 좋습니다.

### MCP 도구 제공자

마지막으로 클라이언트에서 MCP 도구 제공자를 생성합니다:

```java
McpToolProvider toolProvider = McpToolProvider.builder()
    .mcpClients(mcpClient)
    .build();
```

하나의 MCP 도구 제공자는 동시에 여러 클라이언트를 사용할 수 있습니다.
이를 사용하는 경우 특정 서버에서 도구를 검색하는 것이 실패할 때 도구 제공자의 동작을 지정할 수도 있습니다. 이는 `builder.failIfOneServerFails(boolean)` 메서드로 수행됩니다. 기본값은 `false`이며, 이는 도구 제공자가 한 서버의 오류를 무시하고 다른 서버를 계속 진행한다는 의미입니다. `true`로 설정하면 모든 서버의 실패로 인해 도구 제공자가 예외를 발생시킵니다.

또한 MCP 서버는 종종 수십 개의 도구를 제공할 수 있지만 주어진 AI 서비스는 원하지 않는 도구의 사용을 방지하고 환각 가능성을 줄이기 위해 그 중 몇 개만 필요할 수 있습니다. `McpToolProvider`를 사용하면 다음과 같이 이름으로 이러한 도구를 필터링할 수 있습니다:

```java
McpToolProvider toolProvider = McpToolProvider.builder()
    .mcpClients(mcpClient)
    .filterToolNames("get_issue", "get_issue_comments", "list_issues")
    .build();
```

이런 방식으로 이 `ToolProvider`로 구성된 AI 서비스는 언급된 3개의 도구만 사용할 수 있으며, 기존 이슈를 읽을 수는 있지만 새로운 이슈를 생성하는 것은 방지합니다. 더 일반적으로 `ToolProvider`는 `BiPredicate<McpClient, ToolSpecification>`을 통해 도구를 필터링할 수 있습니다. 이는 여러 MCP 클라이언트가 동일하고 충돌하는 이름의 도구를 노출할 때도 유용할 수 있습니다.
예를 들어 다음 `ToolProvider`는 두 MCP 클라이언트에서 도구를 가져오지만 둘 다 `echoInteger`라는 이름의 도구를 가지고 있으므로 `numeric-mcp` 키를 가진 MCP 클라이언트의 도구만 가져옵니다:

```java
McpToolProvider toolProvider = McpToolProvider.builder()
    .mcpClients(mcpClient1, mcpClient2)
    .filter((mcpClient, tool) ->
            !tool.name().startsWith("echoInteger") ||
            mcpClient.key().equals("numeric-mcp"))
    .build();
```

동일한 `McpToolProvider` 빌더에서 `filter` 메서드를 여러 번 호출하면 모든 필터의 논리곱(AND)이 됩니다.

애플리케이션이 런타임에 MCP 서버에 연결하거나 연결을 끊을 수 있도록 기존 `McpToolProvider` 인스턴스에 클라이언트와 필터를 동적으로 추가하고 제거할 수도 있습니다.

도구 제공자를 AI 서비스에 바인딩하려면 AI 서비스 빌더의 `toolProvider` 메서드를 사용하면 됩니다:

```java
Bot bot = AiServices.builder(Bot.class)
    .chatModel(model)
    .toolProvider(toolProvider)
    .build();
```

또는 `Map<ToolSpecification, ToolExecutor>`를 사용하여 도구를 제공할 수 있습니다.

```java
Map<ToolSpecification, ToolExecutor> tools = mcpClient.listTools().stream().collect(Collectors.toMap(
        tool -> tool,
        tool -> new McpToolExecutor(mcpClient)
));
```

도구를 AI 서비스에 바인딩하려면 AI 서비스 빌더의 `tools` 메서드를 사용하면 됩니다:

```java
Bot bot = AiServices.builder(Bot.class)
    .chatModel(model)
    .tools(tools)
    .build();
```

LangChain4j의 도구 지원에 대한 자세한 정보는 [여기](/tutorials/tools)에서 확인할 수 있습니다.

## 로깅

MCP 프로토콜은 서버가 클라이언트에 로그 메시지를 보내는 방법도 정의합니다. 기본적으로 클라이언트의 동작은 이러한 로그 메시지를 변환하여 SLF4J 로거를 사용하여 로그하는 것입니다. 이 동작을 변경하려면 수신된 로그 메시지에 대한 콜백 역할을 하는 `dev.langchain4j.mcp.client.logging.McpLogMessageHandler`라는 인터페이스가 있습니다. `McpLogMessageHandler`의 자체 구현을 만들면 MCP 클라이언트 빌더에 전달하세요:

```java
McpClient mcpClient = new DefaultMcpClient.Builder()
    .transport(transport)
    .logMessageHandler(new MyLogMessageHandler())
    .build();
```

## 리소스

리소스를 작업하는 방법은 두 가지가 있습니다. 애플리케이션이 MCP 클라이언트의 리소스 관련 메서드를 호출하여 프로그래밍 방식으로 리소스에 액세스하거나, 합성 도구(리소스 목록을 얻는 도구와 리소스 내용을 얻는 도구)를 통해 LLM 호출에 리소스를 자동으로 노출하여 채팅 모델이 스스로 리소스를 참조할 수 있도록 하는 옵션이 있습니다.

### 프로그래밍 방식으로 리소스에 액세스하기

서버에서 [MCP 리소스](https://modelcontextprotocol.io/docs/concepts/resources) 목록을 얻으려면 `client.listResources()`를 사용하거나 리소스 템플릿의 경우 `client.listResourceTemplates()`를 사용합니다.
이는 `McpResource` 객체(또는 `McpResourceTemplate`) 목록을 반환합니다. 이들은 리소스의 메타데이터, 가장 중요하게는 URI를 포함합니다.

리소스의 실제 내용을 얻으려면 리소스의 URI를 제공하여 `client.readResource(uri)`를 사용합니다.
이는 `McpResourceContents` 객체 목록을 포함하는 `McpReadResourceResult`를 반환합니다(단일 URI에 더 많은 리소스 내용이 있을 수 있습니다. 예를 들어 URI가 디렉토리를 나타내는 경우). 각 `McpResourceContents` 객체는 바이너리 blob(`McpBlobResourceContents`) 또는 텍스트(`McpTextResourceContents`)를 나타냅니다.

### 합성 도구를 통해 리소스를 자동으로 노출하기

`McpToolProvider`를 빌드할 때 빌더를 사용하여 `McpResourcesAsToolsPresenter` 인스턴스를 설정하면, MCP 도구 제공자는 백킹 MCP 서버에서 지원하는 '일반' 도구와 함께 `provideTools` 메서드의 결과에 두 개의 합성 도구를 자동으로 추가합니다. 하나의 도구는 리소스 목록을 얻기 위한 것이고 다른 하나는 특정 리소스를 얻기 위한 것입니다. LangChain4j는 다음 두 도구를 추가하는 `DefaultMcpResourcesAsToolsPresenter`라는 기본 구현을 제공합니다:

**_참고:_** 이 섹션의 나머지 부분은 `DefaultMcpResourcesAsToolsPresenter`를 설명합니다. 다르게 동작하는 자체 구현을 플러그인할 수 있습니다.

- `list_resources`: 백킹 MCP 서버에서 노출하는 모든 리소스를 나열합니다. 이 도구는 인수를 사용하지 않습니다.
- `get_resource`: 리소스의 내용을 읽습니다. 이 도구는 리소스를 함께 식별하는 두 개의 인수를 사용합니다:
MCP 서버 이름과 URI.

`list_resources`의 출력은 다음과 같은 JSON 배열입니다:

```json
[ {
  "mcpServer" : "alice",
  "uri" : "file:///info",
  "uriTemplate" : null,
  "name" : "basicInfo",
  "description" : "Alice에 대한 기본 정보",
  "mimeType" : "text/plain"
}, {
  "mcpServer" : "bob",
  "uri" : "file:///info",
  "uriTemplate" : null,
  "name" : "basicInfo",
  "description" : "Bob에 대한 기본 정보",
  "mimeType" : "text/plain"
} ]
```

이 배열의 각 문서는 하나의 리소스를 나타냅니다. 각 리소스는 `uri`와 `mcpServer`의 조합으로 식별되며, 여기서 `mcpServer`는 생성 중에 MCP 클라이언트에 할당된 `key` 값입니다(`DefaultMcpClient.Builder#key` 참조).
채팅 모델이 `list_resources` 도구를 호출하면 이 리소스 목록을 받고 `read_resource`를 호출하도록 결정할 수 있습니다. `list_resources`와 `get_resource` 도구의 기본 설명은 대부분의 상황에서 LLM에 사용 방법을 설명하는 데 충분해야 합니다. 그러나 이러한 도구와 인수의 설명을 사용자 정의해야 하는 경우 `DefaultMcpResourcesAsToolsPresenter.Builder`의 메서드를 사용하여 재정의할 수 있습니다.

## 프롬프트

서버에서 [MCP 프롬프트](https://modelcontextprotocol.io/docs/concepts/prompts) 목록을 얻으려면 `client.listPrompts()`를 사용합니다. 이 메서드는 `McpPrompt` 목록을 반환합니다. `McpPrompt`는 프롬프트의 이름과 인수에 대한 정보를 포함합니다.

프롬프트의 실제 내용을 렌더링하려면 `client.getPrompt(name, arguments)`를 사용합니다. 렌더링된 프롬프트는 하나부터 여러 메시지를 포함할 수 있으며 이들은 `McpPromptMessage` 객체로 표현됩니다. 각 `McpPromptMessage`는 메시지의 역할(`user`, `assistant`,...)과 메시지의 실제 내용을 포함합니다. 현재 지원되는 메시지 콘텐츠 유형은: `McpTextContent`, `McpImageContent`, `McpEmbeddedResource`입니다.

`McpPromptMessage.toChatMessage()`를 사용하여 LangChain4j 핵심 API의 일반적인 `dev.langchain4j.data.message.ChatMessage`로 변환할 수 있습니다. 그러나 모든 경우에 가능한 것은 아닙니다. 예를 들어, 프롬프트 메시지의 `role`이 `assistant`이고 텍스트 이외의 콘텐츠를 포함하는 경우 예외를 발생시킵니다. 역할에 관계없이 바이너리 blob 콘텐츠가 있는 메시지를 `ChatMessage`로 변환하는 것은 지원되지 않습니다.

## Docker를 통한 GitHub MCP 서버 사용하기

이제 Model Context Protocol (MCP)을 사용하여 표준화된 방식으로 AI 모델과 외부 도구를 연결하는 방법을 살펴보겠습니다.
다음 예제는 LangChain4j MCP 클라이언트를 통해 GitHub와 상호 작용하여 공개 GitHub 리포지토리에서 최신 커밋을 가져오고 요약합니다.
이를 위해 바퀴를 다시 발명할 필요가 없으며, [MCP GitHub 리포지토리](https://github.com/modelcontextprotocol)에서 사용 가능한 기존 [GitHub MCP 서버 구현](https://github.com/github/github-mcp-server)을 사용할 수 있습니다.

아이디어는 Docker에서 로컬로 실행되는 GitHub MCP 서버에 연결하여 최신 커밋을 가져오고 요약하는 Java 애플리케이션을 구축하는 것입니다.
이 예제는 Java 애플리케이션과 GitHub MCP 서버 간의 통신을 위해 MCP의 stdio 전송 메커니즘을 사용합니다.

## Docker에서 GitHub MCP 서버 패키징 및 실행하기

GitHub와 상호 작용하려면 먼저 Docker에서 GitHub MCP 서버를 설정해야 합니다.
GitHub MCP 서버는 Model Context Protocol을 통해 GitHub와 상호 작용하기 위한 표준화된 인터페이스를 제공합니다.
파일 작업, 리포지토리 관리 및 검색 기능을 가능하게 합니다.

GitHub MCP 서버용 Docker 이미지를 빌드하려면 리포지토리를 복제하거나 코드를 다운로드하여 [MCP 서버 GitHub 리포지토리](https://github.com/modelcontextprotocol/servers/tree/main/src/github)에서 코드를 가져와야 합니다.
그런 다음 루트 디렉토리로 이동하여 다음 Docker 명령을 실행하세요:

```bash
docker build -t mcp/github -f src/github/Dockerfile .
```
`Dockerfile`은 필요한 환경을 설정하고 GitHub MCP 서버 구현을 설치합니다.
빌드되면 이미지가 로컬에서 `mcp/github`로 사용할 수 있습니다.

```bash
docker image ls

REPOSITORY   TAG         IMAGE ID        SIZE
mcp/github   latest      b141704170b1    173MB
```

## 도구 제공자 개발하기

LangChain4j를 사용하여 GitHub MCP 서버에 연결하는 `McpGithubToolsExample`이라는 Java 클래스를 만들어 보겠습니다. 이 클래스는:

* Docker 컨테이너에서 GitHub MCP 서버를 시작합니다 (`docker` 명령은 `/usr/local/bin/docker`에서 사용 가능)
* stdio 전송을 사용하여 연결을 설정합니다
* LLM을 사용하여 LangChain4j GitHub 리포지토리의 마지막 3개 커밋을 요약합니다

> **참고**: 아래 코드에서 GitHub 토큰을 환경 변수 `GITHUB_PERSONAL_ACCESS_TOKEN`으로 전달합니다. 하지만 이는 인증이 필요하지 않은 공개 리포지토리의 일부 작업에는 선택 사항입니다.

구현은 다음과 같습니다:

```java
public static void main(String[] args) throws Exception {

    ChatModel model = OpenAiChatModel.builder()
        .apiKey(System.getenv("OPENAI_API_KEY"))
        .modelName("gpt-4o-mini")
        .logRequests(true)
        .logResponses(true)
        .build();

    McpTransport transport = new StdioMcpTransport.Builder()
        .command(List.of("/usr/local/bin/docker", "run", "-e", "GITHUB_PERSONAL_ACCESS_TOKEN", "-i", "mcp/github"))
        .logEvents(true)
        .build();

    McpClient mcpClient = new DefaultMcpClient.Builder()
        .transport(transport)
        .build();

    ToolProvider toolProvider = McpToolProvider.builder()
        .mcpClients(List.of(mcpClient))
        .build();

    Bot bot = AiServices.builder(Bot.class)
        .chatModel(model)
        .toolProvider(toolProvider)
        .build();

    try {
        String response = bot.chat("LangChain4j GitHub 리포지토리의 마지막 3개 커밋을 요약해주세요");
        System.out.println("응답: " + response);
    } finally {
        mcpClient.close();
    }
}
```

:::note
모든 LLM이 도구를 똑같이 잘 지원하는 것은 아닙니다.
도구를 이해하고 선택하고 올바르게 사용하는 능력은 특정 모델과 그 기능에 크게 의존합니다.
일부 모델은 도구를 전혀 지원하지 않을 수 있으며, 다른 모델은 신중한 프롬프트 엔지니어링이나 추가 시스템 지침이 필요할 수 있습니다.
:::

> **참고**: 이 예제는 Docker를 사용하므로 `/usr/local/bin/docker`에서 사용 가능한 Docker 명령을 실행합니다 (운영 체제에 따라 경로를 변경하세요). Docker 대신 Podman을 사용하려면 명령을 그에 맞게 변경하세요.

## 코드 실행하기

예제를 실행하려면 시스템에서 Docker가 실행 중인지 확인하세요.
또한 OpenAI API 키를 환경 변수 `OPENAI_API_KEY`에 설정하세요.

그런 다음 Java 애플리케이션을 실행합니다. LangChain4j GitHub 리포지토리의 마지막 3개 커밋을 요약한 응답을 받아야 합니다. 예를 들어:

```
LangChain4j GitHub 리포지토리의 마지막 세 개 커밋에 대한 요약입니다:

1. **커밋 [36951f9](https://github.com/langchain4j/langchain4j/commit/36951f9649c1beacd8b9fc2d910a2e23223e0d93)** (날짜: 2025-02-05)
   - **작성자:** Dmytro Liubarskyi
   - **메시지:** `upload-pages-artifact@v3`로 업데이트.
   - **세부사항:** 이 커밋은 페이지 아티팩트 업로드에 사용되는 GitHub Action을 버전 3으로 업데이트합니다.

2. **커밋 [6fcd19f](https://github.com/langchain4j/langchain4j/commit/6fcd19f50c8393729a0878d6125b0bb1967ac055)** (날짜: 2025-02-05)
   - **작성자:** Dmytro Liubarskyi
   - **메시지:** `checkout@v4`, `deploy-pages@v4`, `upload-pages-artifact@v4`로 업데이트.
   - **세부사항:** 이 커밋은 여러 GitHub Actions를 버전 4로 업데이트합니다.

3. **커밋 [2e74049](https://github.com/langchain4j/langchain4j/commit/2e740495d2aa0f16ef1c05cfcc76f91aef6f6599)** (날짜: 2025-02-05)
   - **작성자:** Dmytro Liubarskyi
   - **메시지:** `setup-node@v4`와 `configure-pages@v4`로 업데이트.
   - **세부사항:** 이 커밋은 `setup-node`와 `configure-pages` GitHub Actions를 버전 4로 업데이트합니다.

모든 커밋은 같은 작성자인 Dmytro Liubarskyi가 같은 날에 만들었으며, 다양한 GitHub Actions를 새로운 버전으로 업데이트하는 데 중점을 두었습니다.
```

## AI 서비스 없이 MCP 사용하기

이전 예제는 고수준 AI 서비스 API와 함께 MCP를 사용하는 방법을 보여주었습니다. 그러나 저수준 API를 통해 MCP를 사용하는 것도 가능합니다.
빌드한 `DefaultMcpClient` 인스턴스를 수동으로 사용하여 서버에 대해 명령을 실행할 수 있습니다. 몇 가지 예:

```java
// 서버에서 도구 목록 얻기
List<ToolSpecification> toolSpecifications = mcpClient.listTools();

// MCP 도구에 액세스할 수 있는 ChatRequest 빌드 및 실행
ChatRequest chatRequest = ChatRequest.builder()
        .messages(UserMessage.from("내일 런던의 날씨는 어떨까요?"))
        .toolSpecifications(toolSpecifications)
        .build();
ChatResponse response = chatModel.chat(chatRequest);
AiMessage aiMessage = response.aiMessage();

// LLM이 도구 호출을 요청한 경우 MCP 서버로 전달
if(aiMessage.hasToolExecutionRequests()) {
    for (ToolExecutionRequest req : aiMessage.toolExecutionRequests()) {
        String resultString = mcpClient.executeTool(req);
        // 다음 ChatRequest를 위해 메모리에 추가할 결과를 준비...
        ToolExecutionResultMessage resultMessage = ToolExecutionResultMessage.from(req.id(), req.name(), resultString);
    }
}
```

MCP 클라이언트를 사용하여 프로그래밍 방식으로 도구를 직접 실행하려면(채팅 외부에서) `ToolExecutionRequest` 인스턴스를 수동으로 빌드해야 합니다:

```java
// "a=b" 인수로 "tool1"이라는 도구를 실행하려면
ToolExecutionRequest request = ToolExecutionRequest.builder()
                .name("tool1")
                .arguments("{\"a\": \"b\"}")
                .build();
String toolResult = mcpClient.executeTool(request);
```

## 도구 캐싱에 대한 참고 사항

`DefaultMcpClient`는 MCP 도구의 내부 캐시를 유지합니다. 한 번 검색되면 서버가 목록이 업데이트되었다는 알림을 보내지 않는 한 도구 목록이 MCP 서버에서 다시 요청되지 않습니다. `DefaultMcpClient.evictToolListCache()`를 호출하여 이 캐시를 수동으로 지울 수 있습니다. 캐싱을 완전히 비활성화하려면 클라이언트를 다음과 같이 구성하세요:

```java
McpClient mcpClient = new DefaultMcpClient.Builder()
    .key("MyMCPClient")
    .transport(transport)
    .cacheToolList(false)
    .build();
```

## MCP 레지스트리 클라이언트

LangChain4j는 [MCP 레지스트리](https://registry.modelcontextprotocol.io/docs#/)와 통신할 수 있는 별도의 클라이언트 구현도 제공합니다. 현재는 읽기 전용 작업만 구현되어 있습니다(MCP 서버를 검색할 수 있지만 서버 관리 및 추가는 지원되지 않습니다. 이를 위해서는 [공식 도구](https://github.com/modelcontextprotocol/registry/blob/main/docs/guides/publishing/publish-server.md)를 사용하세요).

**_경고:_** MCP 서버를 발견하고 사용하는 것(특히 로컬에서 실행)은 심각한 보안 위험을 초래할 수 있습니다. 공개 레지스트리에서 찾은 MCP 서버를 실행하기 전에 신뢰할 수 있는지 확인하세요.

레지스트리 클라이언트는 `dev.langchain4j.mcp.registryclient` 패키지에 있으며 다음과 같이 초기화할 수 있습니다:

```java
McpRegistryClient client = DefaultMcpRegistryClient.builder()
        .baseUrl("레지스트리의-URL")
        .build();
```

기본 URL이 제공되지 않으면 기본값으로 공식 레지스트리가 사용됩니다 (https://registry.modelcontextprotocol.io).
그런 다음 MCP 서버를 검색하려면 `registry.listServers(McpServerListRequest)` 메서드를 사용합니다. `McpServerListRequest` 객체는 `McpServerListRequest.Builder` 클래스를 사용하여 빌드할 수 있습니다. LangChain4j의 Java API는 공식 [MCP 레지스트리 참조](https://registry.modelcontextprotocol.io/docs)에 설명된 대로 MCP 레지스트리의 REST API를 밀접하게 반영합니다.
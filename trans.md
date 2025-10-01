# LangChain4j 문서 번역 가이드

## 📌 번역 대상
- **위치**: `docs-ko` 디렉토리 내 모든 `.md` 및 `.mdx` 파일
- **백업**: `docs-ko-bak` 디렉토리에 원본 보존

## 1. AI 에이전트 개발 용어집

### 핵심 용어 (반드시 일관성 유지)

| 영어 | 한글 | 설명 | 사용 예시 |
|------|------|------|----------|
| Agent | 에이전트 | AI 에이전트를 지칭 | "The agent processes..." → "에이전트가 처리..." |
| LLM (Large Language Model) | LLM (대규모 언어 모델) | 약어 우선, 괄호로 한글 병기 | "LLM을 사용하여..." |
| Embedding | 임베딩 | 벡터 변환 과정/결과 | "텍스트를 임베딩으로 변환" |
| Vector Store | 벡터 스토어 | 임베딩 저장소 | "벡터 스토어에 저장" |
| RAG (Retrieval Augmented Generation) | RAG (검색 증강 생성) | 약어 우선 사용 | "RAG 파이프라인 구축" |
| Prompt | 프롬프트 | 입력 지시문 | "프롬프트 엔지니어링" |
| Token | 토큰 | 텍스트 처리 단위 | "토큰 제한: 4096" |
| Context | 컨텍스트 | 문맥 정보 | "컨텍스트 윈도우" |
| Fine-tuning | 파인튜닝 | 모델 미세 조정 | "모델을 파인튜닝하여" |
| Inference | 추론 | 모델 실행/예측 | "추론 시간 단축" |
| Guardrails | 가드레일 | 안전 제약/규칙 | "가드레일을 설정하여" |
| Hallucination | 환각 | 잘못된 정보 생성 | "환각 현상 방지" |
| Chain | 체인 | 연결된 처리 과정 | "처리 체인 구성" |
| Memory | 메모리 | 대화 기록 저장 | "대화 메모리 관리" |
| Tool/Function Calling | 도구/함수 호출 | 외부 기능 실행 | "도구 호출을 통해" |
| Streaming | 스트리밍 | 실시간 응답 전송 | "응답을 스트리밍으로" |
| Template | 템플릿 | 프롬프트 템플릿 | "프롬프트 템플릿 정의" |
| Parser | 파서 | 문서 분석기 | "PDF 파서 사용" |
| Loader | 로더 | 문서 불러오기 도구 | "문서 로더 설정" |
| Splitter | 스플리터 | 텍스트 분할기 | "텍스트 스플리터로 분할" |
| Retriever | 리트리버 | 정보 검색기 | "리트리버가 관련 정보 검색" |
| Reranking | 리랭킹 | 재순위 매기기 | "검색 결과를 리랭킹" |
| OpenAI | OpenAI | 회사명 (그대로 표기) | "OpenAI API 사용" |
| Azure | Azure | 서비스명 (그대로 표기) | "Azure OpenAI 서비스" |
| Moderation | 모더레이션 | 콘텐츠 검토/필터링 | "콘텐츠 모더레이션" |
| Structured Output | 구조화된 출력 | JSON 등 형식화된 결과 | "구조화된 출력 생성" |
| Observability | 관찰 가능성 | 시스템 모니터링 능력 | "관찰 가능성 향상" |
| Multimodal | 멀티모달 | 다중 입력 형식 | "멀티모달 처리 지원" |

### 프레임워크/라이브러리 용어

| 영어 | 한글 | 설명 |
|------|------|------|
| Spring Boot | Spring Boot | 그대로 표기 |
| Quarkus | Quarkus | 그대로 표기 |
| Micronaut | Micronaut | 그대로 표기 |
| Maven | Maven | 그대로 표기 |
| Gradle | Gradle | 그대로 표기 |
| Dependency | 의존성 | 라이브러리 의존 관계 |
| Bean | 빈 | Spring 빈 (그대로 표기) |
| Annotation | 어노테이션 | @ 표기법 |
| Configuration | 설정/구성 | 문맥에 따라 선택 |
| Property | 프로퍼티 | 속성/설정값 |
| Repository | 리포지토리 | 저장소 패턴 |
| Service | 서비스 | 서비스 계층 |
| Controller | 컨트롤러 | 컨트롤러 계층 |

### 서비스/플랫폼 명칭 (원문 유지) 🔤

다음 서비스/플랫폼 이름은 **절대 번역하지 않고 원문 그대로 표기**:

#### 클라우드 플랫폼
- **Amazon/AWS**: Amazon S3, Amazon Bedrock, AWS
- **Azure**: Azure Blob Storage, Azure OpenAI, Azure AI Search, Azure Cosmos DB
- **Google Cloud**: Google Cloud Storage, Google Vertex AI, Google AI Gemini, Google PaLM
- **Alibaba Cloud**: DashScope, Tablestore
- **OVH**: OVH AI

#### AI/ML 서비스
- **OpenAI**: OpenAI, GPT, DALL-E
- **Anthropic**: Anthropic, Claude
- **Hugging Face**: Hugging Face
- **Cohere**: Cohere
- **Mistral AI**: Mistral AI
- **Ollama**: Ollama
- **Workers AI**: Cloudflare Workers AI
- **Qianfan**: Baidu Qianfan
- **Zhipu AI**: Zhipu AI
- **Voyage AI**: Voyage AI
- **Jina AI**: Jina AI
- **Nomic**: Nomic
- **Xinference**: Xinference
- **JLama**: JLama
- **Local AI**: Local AI
- **Watsonx**: IBM Watsonx
- **OCI GenAI**: Oracle Cloud Infrastructure GenAI

#### 데이터베이스/벡터 스토어
- **Pinecone**: Pinecone
- **Qdrant**: Qdrant
- **Weaviate**: Weaviate
- **Vespa**: Vespa
- **Vearch**: Vearch
- **Milvus**: Milvus
- **Chroma**: Chroma
- **Redis**: Redis
- **Elasticsearch**: Elasticsearch
- **OpenSearch**: OpenSearch
- **Neo4j**: Neo4j
- **MongoDB Atlas**: MongoDB Atlas
- **Cassandra**: Apache Cassandra
- **Astra DB**: DataStax Astra DB
- **ClickHouse**: ClickHouse
- **Couchbase**: Couchbase
- **MariaDB**: MariaDB
- **PostgreSQL/PGVector**: PostgreSQL, PGVector
- **Oracle**: Oracle Database
- **AlloyDB**: Google AlloyDB
- **Infinispan**: Infinispan
- **Coherence**: Oracle Coherence
- **DuckDB**: DuckDB
- **Cloud SQL**: Google Cloud SQL

#### 프레임워크/도구
- **Spring Boot**: Spring Boot
- **Quarkus**: Quarkus
- **Micronaut**: Micronaut
- **Helidon**: Oracle Helidon
- **Maven**: Apache Maven
- **Gradle**: Gradle
- **GitHub**: GitHub
- **GitLab**: GitLab
- **Docker**: Docker
- **Kubernetes**: Kubernetes
- **Playwright**: Playwright
- **Selenium**: Selenium
- **Apache Tika**: Apache Tika
- **Apache PDFBox**: Apache PDFBox
- **Apache POI**: Apache POI
- **GraalVM**: GraalVM Polyglot
- **Judge0**: Judge0

#### 웹 검색 엔진
- **Google Custom Search**: Google Custom Search
- **SearchAPI**: SearchAPI
- **SearxNG**: SearxNG
- **Tavily**: Tavily

#### 기타 서비스
- **Tencent COS**: Tencent Cloud Object Storage
- **Imagen**: Google Imagen

**중요**: 위 목록의 서비스명이 문서에 나타날 때는 항상 원문 그대로 표기하며, 설명이 필요한 경우 괄호로 한글 설명을 병기할 수 있음.
예: "OpenAI API를 사용하여..." (번역하지 않음)
예: "Azure Blob Storage에 파일을 업로드..." (번역하지 않음)

## 2. 번역 규칙

### 2.1 기본 원칙
1. **자연스러운 한국어**: 직역보다 의미 전달 우선
2. **일관성 유지**: 동일 용어는 문서 전체에서 동일하게 번역
3. **기술 용어 보존**: 널리 사용되는 영어 기술 용어는 그대로 유지
4. **가독성 우선**: 문장이 길면 적절히 나누어 번역

### 2.2 코드 내 번역 규칙

#### Java 주석 번역
```java
// Before
// This class handles the conversation with LLM
/*
 * Configure the embedding model
 * with specific parameters
 */

// After
// 이 클래스는 LLM과의 대화를 처리합니다
/*
 * 특정 매개변수로
 * 임베딩 모델을 구성합니다
 */
```

#### 문자열 프롬프트 번역
```java
// Before
String prompt = "You are a helpful assistant. Answer the following question:";
String systemMessage = "Summarize the text in 3 bullet points";

// After
String prompt = "당신은 유용한 어시스턴트입니다. 다음 질문에 답변해주세요:";
String systemMessage = "텍스트를 3개의 bullet point로 요약하세요";
```

#### 예외 메시지 번역
```java
// Before
throw new IllegalArgumentException("Model name cannot be null");

// After
throw new IllegalArgumentException("모델 이름은 null일 수 없습니다");
```

### 2.3 마크다운 번역 규칙

#### 제목과 섹션
- 모든 제목을 한글로 번역
- 영어 제목을 괄호로 병기 가능 (중요한 경우)
- **제목 레벨(#의 개수)은 절대 변경하지 않음**
```markdown
## Getting Started → ## 시작하기
### Configuration → ### 설정
#### Advanced Options → #### 고급 옵션
```

#### 문서 구조 보존 원칙 🚨
- **절대 변경 금지 항목:**
  - 제목 계층 구조 (# 개수)
  - 섹션 순서 및 배치
  - 코드 블록 위치
  - 이미지/다이어그램 위치
  - 목록 들여쓰기 레벨
  - 테이블 열/행 수
  - 각주 번호 및 위치
  - 앵커 링크 (#section-name)

- **구조 검증 방법:**
  - 원본과 번역본의 제목 개수 일치 확인
  - 코드 블록 개수 일치 확인
  - 목록 항목 수 일치 확인
  - 문단 구분 유지 확인

#### 코드 블록
- 코드 블록 내부의 주석만 번역
- 코드 자체는 변경하지 않음
- 코드 설명 텍스트는 모두 번역
- **코드 블록의 위치와 순서 절대 보존**

#### 링크와 참조
- 링크 텍스트는 번역, URL은 유지
- 이미지 alt 텍스트 번역
- **내부 앵커 링크는 변경 금지**
```markdown
[Official Documentation](https://docs.example.com)
→ [공식 문서](https://docs.example.com)

[See Configuration](#configuration)
→ [설정 참조](#configuration)  // 앵커는 유지
```

#### 테이블
- 헤더와 내용 모두 번역
- 기술 용어는 용어집 참조
- **테이블 구조(열, 행) 절대 변경 금지**
- **정렬 기호(:|:---:|---:) 유지**

### 2.4 특수 케이스 처리

#### API 키/환경 변수
```java
// 환경 변수명은 유지, 설명만 번역
System.getenv("OPENAI_API_KEY"); // OpenAI API 키를 환경 변수에서 가져옵니다
```

#### 로그 메시지
```java
// 개발자용 로그는 영어 유지, 사용자용 메시지는 번역
logger.debug("Processing embeddings..."); // 유지
System.out.println("Processing completed successfully");
→ System.out.println("처리가 성공적으로 완료되었습니다");
```

## 3. 번역 품질 기준 및 검수 조건

### 3.1 필수 완수 조건 ✅

1. **용어 일관성** (Critical)
   - 용어집에 정의된 용어를 100% 준수
   - 같은 용어가 다르게 번역된 경우 → ❌ 재작업

2. **코드 무결성** (Critical)
   - 코드 실행에 영향 없음 확인
   - 변수명, 메서드명, 클래스명 변경 금지
   - 문자열 내 이스케이프 문자 처리 확인

3. **완성도** (Required)
   - 모든 텍스트 콘텐츠 번역 완료
   - 주석 번역 누락 없음
   - 프롬프트 문자열 번역 완료

4. **형식 보존** (Required)
   - 마크다운 형식 유지
   - 코드 블록 구조 보존
   - 링크와 참조 정상 작동

5. **문서 구조 보존** (Critical) ⚠️
   - 원본 문서의 구조를 절대 변경하지 않음
   - 섹션 순서 유지
   - 제목 계층 구조(#, ##, ###) 그대로 유지
   - 목록(번호, 불릿) 구조 보존
   - 테이블 구조 유지
   - 코드 블록 위치 보존
   - 이미지/다이어그램 위치 유지
   - 각주, 인용구 형식 보존
   - 원본과 1:1 대응되는 구조 유지

### 3.2 품질 평가 기준

| 항목 | 가중치 | 합격 기준 | 측정 방법 |
|------|--------|----------|-----------|
| 용어 정확성 | 30% | 95% 이상 | 용어집 대조 검사 |
| 문법 정확성 | 25% | 90% 이상 | 한국어 문법 검사 |
| 자연스러움 | 20% | 85% 이상 | 가독성 평가 |
| 기술적 정확성 | 25% | 100% | 코드 실행 테스트 |

### 3.3 재검수 트리거 조건 🔄

다음 중 하나라도 해당시 **전체 재검수** 필요:

1. **Critical 오류**
   - [ ] 코드 실행 오류 발생
   - [ ] 용어집 위반 5개 이상
   - [ ] 원문 의미 왜곡

2. **Major 오류**
   - [ ] 번역 누락 섹션 존재
   - [ ] 문법 오류 10개 이상
   - [ ] 일관성 없는 번역 패턴

3. **Minor 오류** (누적시)
   - [ ] 오타 20개 이상
   - [ ] 어색한 표현 15개 이상
   - [ ] 형식 오류 10개 이상

### 3.4 검수 체크리스트

#### 1차 자가 검수 (번역 직후)
- [ ] 모든 텍스트 번역 완료
- [ ] 코드 주석 번역 확인
- [ ] 프롬프트 문자열 번역 확인
- [ ] 용어집 준수 여부
- [ ] 마크다운 형식 유지

#### 2차 기술 검수
- [ ] 코드 샘플 실행 가능
- [ ] API 호출 예제 정확성
- [ ] 기술 용어 적절성
- [ ] 버전 정보 정확성

#### 최종 검수
- [ ] 전체 문서 일관성
- [ ] 상호 참조 링크 작동
- [ ] 목차와 내용 일치
- [ ] 최종 가독성 확인

## 4. 번역 프로세스

### 4.1 작업 순서
1. **원본 백업 확인**: `docs-ko-bak` 디렉토리 확인
2. **파일 크기 확인 및 분할**:
   - 30KB 이상의 파일은 자동으로 3등분하여 번역
   - 분할 기준: 주요 섹션(##) 또는 논리적 구분점
3. **파일 단위 번역**: 한 파일씩 완전히 번역
4. **자가 검수**: 체크리스트 확인
5. **커밋**: 파일별 또는 섹션별 커밋

### 4.2 대용량 파일 처리 지침 📁

#### 파일 크기 기준
- **일반 파일**: 30KB 미만 → 일괄 번역
- **대용량 파일**: 30KB 이상 → 3등분하여 번역
- **초대용량 파일**: 100KB 이상 → 더 작은 단위로 분할 고려

#### 분할 번역 프로세스
1. **파일 분석**
   ```bash
   # 파일 크기 확인
   ls -lh [파일명]

   # 줄 수 확인
   wc -l [파일명]

   # 주요 섹션 확인
   grep "^##" [파일명]
   ```

2. **논리적 분할**
   - **Part 1**: 파일 시작부터 첫 번째 주요 구분점까지
   - **Part 2**: 첫 번째 구분점부터 두 번째 구분점까지
   - **Part 3**: 두 번째 구분점부터 파일 끝까지

   분할 기준 우선순위:
   - 1순위: 주요 섹션 헤더 (`##` 레벨)
   - 2순위: 논리적 주제 변경점
   - 3순위: 코드 블록 경계
   - 4순위: 단락 구분

3. **임시 파일 생성**
   ```bash
   # Part 1 생성
   head -n [줄번호] [원본파일] > [원본파일].part1.md

   # Part 2 생성
   sed -n '[시작줄],[끝줄]p' [원본파일] > [원본파일].part2.md

   # Part 3 생성
   tail -n +[줄번호] [원본파일] > [원본파일].part3.md
   ```

4. **각 파트 번역**
   - 각 파트를 독립적으로 번역
   - 용어 일관성 유지 필수
   - 문맥 연속성 확인

5. **번역 파일 병합**
   ```bash
   # 번역된 파트들을 하나로 합치기
   cat [파일].part1.translated.md \
       [파일].part2.translated.md \
       [파일].part3.translated.md > [파일].md
   ```

6. **병합 후 검증**
   - [ ] 전체 구조 일치 확인
   - [ ] 섹션 연결 부분 자연스러움 확인
   - [ ] 용어 일관성 재검증
   - [ ] 중복 또는 누락 내용 확인
   - [ ] 코드 블록 경계 정상 여부
   - [ ] 링크 및 참조 작동 확인

#### 분할 번역 시 주의사항 ⚠️
- **컨텍스트 유지**: 각 파트 번역 시 전체 문서의 맥락 고려
- **용어 일관성**: 모든 파트에서 동일한 용어집 사용
- **참조 보존**: 내부 링크나 상호 참조가 깨지지 않도록 주의
- **번호 연속성**: 번호 목록이 파트를 걸쳐 있을 경우 연속성 유지
- **코드 블록 무결성**: 코드 블록이 파트 경계에서 분리되지 않도록 주의

### 4.3 병합 검증 체크리스트
번역된 파트들을 병합한 후 반드시 확인:
- [ ] 원본과 동일한 총 줄 수 (±5% 허용)
- [ ] 모든 섹션 헤더 존재 및 순서 일치
- [ ] 코드 블록 개수 일치
- [ ] 테이블 구조 정상
- [ ] 이미지 및 링크 정상 작동
- [ ] 문단 구분 자연스러움
- [ ] 전체 문서 흐름 검증

### 4.4 예외 처리
- **번역하지 않는 항목**:
  - 코드 블록 내 실제 코드
  - URL, 파일 경로
  - 명령어 (mvn, gradle, java 등)
  - 패키지명, 클래스명
  - 라이브러리 이름

### 4.5 의문 사항 처리
- 애매한 용어는 영어 병기: `임베딩(Embedding)`
- 기술적 설명은 정확성 우선
- 문맥상 여러 해석 가능시 → 주석으로 대안 제시

## 5. 파일별 특수 지침

### 튜토리얼 문서 (`tutorials/*.md`)
- 단계별 설명 명확히
- 코드와 설명의 연결성 유지
- 초보자 관점 고려

### 통합 문서 (`integrations/**/*.md`)
- 제품명/서비스명 유지
- 설정 키 값 변경 금지
- 공식 문서 링크 유지

### API 문서
- 메서드 시그니처 유지
- 파라미터 설명 상세히
- 반환값 설명 정확히

## 6. 커밋 메시지 규칙

```
docs(ko): [파일명] 한글 번역 완료

- 용어집 기준 적용
- 코드 주석 번역
- 프롬프트 문자열 번역
```

## 7. 주의사항 ⚠️

1. **절대 변경 금지**
   - 패키지 구조
   - 클래스/메서드/변수명
   - 파일명과 경로
   - 코드 로직
   - **문서 구조 및 레이아웃**
   - **제목 계층 구조 (# 개수)**
   - **섹션 순서**
   - **코드 블록 위치**
   - **목록 구조 및 들여쓰기**
   - **테이블 구조**
   - **내부 앵커 링크**

2. **신중히 처리**
   - 버전 특정 정보
   - 성능 수치
   - 라이선스 정보
   - 보안 관련 내용

3. **문의 필요 사항**
   - 새로운 용어 등장
   - 기술적 오류 의심
   - 원문 자체의 오류

## 8. 구조 보존 검증 체크리스트 📋

번역 완료 후 반드시 다음 사항을 확인:

- [ ] **제목 구조**: 원본과 동일한 제목 개수 및 레벨
- [ ] **섹션 순서**: 모든 섹션이 원본과 동일한 순서
- [ ] **코드 블록**: 위치와 개수가 원본과 일치
- [ ] **목록 구조**: 번호/불릿 목록의 구조와 들여쓰기 일치
- [ ] **테이블**: 행과 열의 수가 원본과 동일
- [ ] **링크**: 모든 내부 링크 작동 확인
- [ ] **이미지**: 이미지 위치 및 경로 유지
- [ ] **문단 구분**: 원본의 문단 구분 유지
- [ ] **특수 요소**: 각주, 인용구, 경고 박스 등 위치 유지

**구조 불일치 발견시**: 즉시 번역 중단 → 원본 구조 재확인 → 처음부터 재번역

---

**마지막 업데이트**: 2024년 문서 번역 프로젝트 시작
**버전**: 1.0.0
---
sidebar_position: 2
---

# Google Cloud Storage

Google Cloud Storage (GCS)에서 문서를 로드할 수 있는 문서 로더입니다.

## Maven 의존성

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-document-loader-google-cloud-storage</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```

## API

- `GoogleCloudStorageDocumentLoader`

## 인증

인증은 다음 경우 자동으로 처리됩니다:
* 애플리케이션이 Google Cloud Platform에서 실행 중인 경우 (Cloud Run, App Engine, Compute Engine 등)
* 로컬 머신에서 실행할 때 Google의 `gcloud` SDK를 통해 이미 인증된 경우

프로젝트 ID만 지정하여 로더를 생성하면 됩니다:

```java
GoogleCloudStorageDocumentLoader gcsLoader = GoogleCloudStorageDocumentLoader.builder()
    .project(System.getenv("GCP_PROJECT_ID"))
    .build();
```

그렇지 않은 경우, 서비스 계정 키를 다운로드하고 이를 가리키는 환경 변수를 내보낸 경우 `Credentials`를 지정할 수 있습니다:

```java
GoogleCloudStorageDocumentLoader gcsLoader = GoogleCloudStorageDocumentLoader.builder()
    .project(System.getenv("GCP_PROJECT_ID"))
    .credentials(GoogleCredentials.fromStream(new FileInputStream(System.getenv("GOOGLE_APPLICATION_CREDENTIALS"))))
    .build();
```

[자격 증명](https://cloud.google.com/docs/authentication/application-default-credentials)에 대해 자세히 알아보세요.

공개 버킷에 액세스할 때는 인증이 필요하지 않습니다.

## 예제

### GCS 버킷에서 단일 파일 로드

```java
GoogleCloudStorageDocumentLoader gcsLoader = GoogleCloudStorageDocumentLoader.builder()
    .project(System.getenv("GCP_PROJECT_ID"))
    .build();

Document document = gcsLoader.loadDocument("BUCKET_NAME", "FILE_NAME.txt", new TextDocumentParser());
```

### GCS 버킷에서 모든 파일 로드

```java
GoogleCloudStorageDocumentLoader gcsLoader = GoogleCloudStorageDocumentLoader.builder()
    .project(System.getenv("GCP_PROJECT_ID"))
    .build();

List<Document> documents = gcsLoader.loadDocuments("BUCKET_NAME", new TextDocumentParser());
```

### glob 패턴을 사용하여 GCS 버킷에서 모든 파일 로드

```java
GoogleCloudStorageDocumentLoader gcsLoader = GoogleCloudStorageDocumentLoader.builder()
    .project(System.getenv("GCP_PROJECT_ID"))
    .build();

List<Document> documents = gcsLoader.loadDocuments("BUCKET_NAME", "*.txt", new TextDocumentParser());
```

더 많은 코드 샘플은 통합 테스트 클래스를 참조하세요:
- [GoogleCloudStorageDocumentLoaderIT](https://github.com/langchain4j/langchain4j/blob/main/document-loaders/langchain4j-document-loader-google-cloud-storage/src/test/java/dev/langchain4j/data/document/loader/gcs/GoogleCloudStorageDocumentLoaderIT.java)

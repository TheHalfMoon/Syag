# Syag — 빠른 시작

Syag는 로컬 소스 코드와 문서를 개발자와 코딩 어시스턴트가 검색할 수 있는 지식 그래프로 변환합니다.

## 설치

Git과 uv를 설치하세요. 패키지는 아직 PyPI에 공개되지 않았으므로 공식 소스를 사용하세요.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## 로컬 분석

프로젝트 폴더에서 backend를 none으로 설정하세요. 코드 분석에는 모델이나 유료 API가 필요하지 않습니다.

Bash / Zsh:

~~~sh
export SYAG_BACKEND=none
syag extract . --code-only --max-workers 1
syag cluster-only . --no-label
~~~

Windows PowerShell:

~~~powershell
$env:SYAG_BACKEND = 'none'
syag extract . --code-only --max-workers 1
syag cluster-only . --no-label
~~~

syag-out/graph.html

~~~sh
syag tree
syag export callflow-html
~~~

## 검색 및 통합

함수 이름을 실제 프로젝트의 이름으로 바꾸고 필요한 통합만 선택하세요. 결과를 검증하세요.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## 추가 정보

문서 분석에는 로컬 Ollama를 구성할 수 있습니다. 전체 가이드는 MCP, 내보내기, 업데이트, 개인정보 보호를 다룹니다. 웹사이트와 호스팅 서비스는 아직 포함되지 않습니다.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

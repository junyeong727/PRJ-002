# 개발 환경 설정 안내

간단한 다언어 개발 환경 템플릿입니다. 이 워크스페이스는 Python, Node.js, Go, Rust 등 여러 언어의 기본 설정과 VS Code 권장 확장, 디버그/빌드 작업을 포함합니다.

설정 요약
- VS Code 권장 확장: Python, Pylance, ESLint, Prettier, Go, Rust Analyzer
- 프로젝트 샘플: `requirements.txt`, `package.json`, `go.mod`, `Cargo.toml`

빠른 시작

1) VS Code에서 이 폴더 열기
2) 권장 확장 설치: `.vscode/extensions.json`을 참고
3) Python 설정
   - 가상환경 생성:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

4) Node 설정

```powershell
npm install
```

5) Go 설정

```powershell
go mod tidy
```

6) Rust 설정

```powershell
cargo build
```

VS Code 작업(Task)
- `Run: Install Node deps` — `npm install`
- `Run: Create Python venv` — 가상환경 생성

더 필요한 언어나 도구가 있으면 알려주세요.

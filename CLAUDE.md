# CLAUDE.md

이 파일은 Claude Code(claude.ai/code)가 이 저장소의 코드를 다룰 때 참고할 안내를 담고 있습니다.

## 작업 규칙

- 사용자는 코딩 초보자입니다. 설명은 쉬운 한국어로 합니다.
- 코드에는 한국어 주석을 답니다.
- 새 패키지를 설치하기 전에 왜 필요한지 먼저 설명합니다.
- 파이썬 실행은 `uv run`, 패키지 설치는 `uv add`를 사용합니다.
- 사용자 입력(`input()` 등)을 받는 프로그램은 직접 실행하지 않고, 사용자가 실행할 명령만 알려 줍니다.

## 프로그램 개요

터미널에서 쓰는 할 일 관리 프로그램입니다. 실행: `uv run main.py`

- 메뉴: 1. 목록 보기  2. 추가  3. 완료  4. 삭제  5. 종료. 5번을 고를 때까지 `main()`의 `while True` 반복문이 메뉴를 다시 보여 줍니다.
- 목록은 rich의 `Table`로 번호·상태·할 일 세 칸 표로 보여 줍니다. 완료된 항목의 상태는 초록색 "완료", 나머지는 "미완료"입니다.
- 할 일 제목은 rich 마크업(`[...]`)으로 해석되지 않도록 `Text(...)`로 감싸서 출력합니다.
- 완료·삭제에서 번호를 받을 때는 `ask_number()`가 입력을 검사하고, 리스트 위치(0부터 시작)를 돌려줍니다. 잘못된 입력이면 `None`을 돌려줍니다.

## 파일 구조

- `main.py`: 프로그램 전체 (함수: `load_todos`, `save_todos`, `show_menu`, `show_todos`, `add_todo`, `ask_number`, `complete_todo`, `delete_todo`, `main`)
- `todos.json`: 할 일 데이터 (프로그램이 자동으로 만듦)
- `pyproject.toml` / `uv.lock`: 의존성 정보 (현재 의존성은 `rich` 하나)

## 데이터 저장 방식 (todos.json)

- `main.py`와 같은 폴더의 `todos.json`에 저장합니다 (`TODO_FILE = Path(__file__).parent / "todos.json"`). 어느 폴더에서 실행해도 같은 파일을 씁니다.
- 형식: 할 일 딕셔너리들의 리스트입니다. 한글이 그대로 보이도록 UTF-8, `ensure_ascii=False`, `indent=2`로 저장합니다.
  ```json
  [
    { "title": "우유 사기", "done": false }
  ]
  ```
- 시작할 때 `load_todos()`로 불러오고, 파일이 없으면 빈 목록으로 시작합니다.
- 추가·완료·삭제할 때마다 바로 `save_todos()`로 파일 전체를 다시 씁니다.
- JSON 형식이 망가진 파일은 따로 처리하지 않아서, 시작할 때 오류가 납니다.

테스트, 린터, 포매터는 아직 설정되어 있지 않습니다.

## 도구

- **uv**로 관리합니다. Python 버전은 `.python-version`에서 3.15로 고정되어 있고, `requires-python = ">=3.15"`입니다.
- `--no-package`로 만들었기 때문에 설치용 패키지가 아니라 애플리케이션입니다. `[build-system]`과 `src/` 레이아웃이 없습니다. 모듈은 프로젝트 루트에 두고 바로 import하며, 프로젝트 자체는 `.venv`에 설치되지 않습니다.
- pip이나 venv를 직접 쓰지 말고 모든 작업을 uv로 합니다.
  - 실행: `uv run main.py`
  - 의존성 추가: `uv add <패키지>` (개발용은 `uv add --dev <패키지>`)
  - 환경 동기화: `uv sync`
- `uv.lock`은 커밋하고, `.venv/`는 커밋하지 않습니다.

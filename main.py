# 할 일 관리 프로그램
# 할 일 목록은 todos.json 파일에 저장되어, 프로그램을 껐다 켜도 남아 있습니다.

# json: 파이썬 데이터를 파일에 글자로 저장하고 다시 읽어 오는 도구
# Path: 파일 경로를 다루는 도구
# (둘 다 파이썬에 기본으로 들어 있어서 따로 설치할 필요가 없습니다.)
import json
from pathlib import Path

# rich: 터미널에 색깔 글자와 표를 그려 주는 패키지 (uv add rich로 설치)
# Console: 화면에 출력하는 도구, Table: 표, Text: 글자 조각
from rich.console import Console
from rich.table import Table
from rich.text import Text

# 저장 파일 위치: 이 main.py 파일과 같은 폴더의 todos.json
TODO_FILE = Path(__file__).parent / "todos.json"

# 표를 화면에 출력할 때 쓸 rich 콘솔
console = Console()


def load_todos():
    """todos.json에서 할 일 목록을 불러옵니다. 파일이 없으면 빈 목록을 돌려줍니다."""
    if not TODO_FILE.exists():
        return []
    # encoding="utf-8": 한글이 깨지지 않도록 지정합니다.
    with open(TODO_FILE, encoding="utf-8") as f:
        return json.load(f)


def save_todos(todos):
    """할 일 목록을 todos.json에 저장합니다."""
    with open(TODO_FILE, "w", encoding="utf-8") as f:
        # ensure_ascii=False: 한글을 그대로 저장합니다.
        # indent=2: 사람이 읽기 좋게 줄을 바꾸고 들여씁니다.
        json.dump(todos, f, ensure_ascii=False, indent=2)


def show_menu():
    """메뉴를 화면에 보여 줍니다."""
    print()
    print("===== 할 일 관리 =====")
    print("1. 목록 보기")
    print("2. 추가")
    print("3. 완료")
    print("4. 삭제")
    print("5. 종료")
    print("6. 검색")


def print_table(rows, title):
    """(번호, 할 일) 묶음들을 번호, 상태, 할 일 세 칸짜리 표로 보여 줍니다."""
    # 표를 만들고 맨 위 제목 줄(칸 이름)을 정합니다.
    table = Table(title=title)
    table.add_column("번호", justify="right")  # 숫자는 오른쪽 정렬
    table.add_column("상태", justify="center")  # 상태는 가운데 정렬
    table.add_column("할 일")

    for number, todo in rows:
        # 완료한 일은 초록색 "완료", 아직 안 한 일은 그냥 "미완료"로 표시합니다.
        if todo["done"]:
            status = Text("완료", style="green")
        else:
            status = Text("미완료")
        # 제목을 Text로 감싸면 제목에 [ ] 같은 기호가 있어도 그대로 보입니다.
        table.add_row(str(number), status, Text(todo["title"]))

    console.print(table)


def show_todos(todos):
    """할 일 목록 전체를 표로 보여 줍니다."""
    if not todos:
        print("할 일이 없습니다.")
        return
    # enumerate(..., start=1): 1번부터 번호를 붙여 (번호, 할 일) 묶음으로 만듭니다.
    print_table(enumerate(todos, start=1), "할 일 목록")


def search_todos(todos):
    """검색어를 입력받아, 제목에 검색어가 들어간 할 일만 표로 보여 줍니다."""
    if not todos:
        print("할 일이 없습니다.")
        return
    keyword = input("검색어: ").strip()
    if not keyword:
        print("검색어가 비어 있습니다.")
        return

    # 제목에 검색어가 들어간 할 일만 골라 담습니다.
    # 번호는 전체 목록의 번호를 그대로 써서, 완료·삭제할 때 같은 번호를 쓸 수 있게 합니다.
    # lower(): 영어 대문자를 소문자로 바꿔서, 대소문자를 가리지 않고 찾습니다.
    found = []
    for number, todo in enumerate(todos, start=1):
        if keyword.lower() in todo["title"].lower():
            found.append((number, todo))

    if not found:
        print(f"'{keyword}'이(가) 들어간 할 일이 없습니다.")
        return
    print_table(found, f"'{keyword}' 검색 결과")


def add_todo(todos):
    """새 할 일을 입력받아 목록에 추가합니다."""
    # strip(): 앞뒤 공백을 지웁니다.
    title = input("할 일 제목: ").strip()
    if not title:
        print("제목이 비어 있어서 추가하지 않았습니다.")
        return
    # 할 일 하나는 '제목'과 '완료 여부'를 가진 딕셔너리로 저장합니다.
    todos.append({"title": title, "done": False})
    save_todos(todos)  # 바뀐 내용을 바로 저장합니다.
    print(f"'{title}'을(를) 추가했습니다.")


def ask_number(todos):
    """할 일 번호를 입력받아 목록의 위치(0부터 시작)를 돌려줍니다.
    잘못 입력하면 None을 돌려줍니다."""
    if not todos:
        print("할 일이 없습니다.")
        return None
    show_todos(todos)
    text = input("번호를 입력하세요: ").strip()
    # isdigit(): 숫자로만 이루어져 있는지 확인합니다.
    if not text.isdigit():
        print("숫자를 입력해 주세요.")
        return None
    number = int(text)
    if number < 1 or number > len(todos):
        print("없는 번호입니다.")
        return None
    # 화면의 번호는 1부터, 리스트의 위치는 0부터 시작하므로 1을 뺍니다.
    return number - 1


def complete_todo(todos):
    """고른 할 일을 완료로 표시합니다."""
    index = ask_number(todos)
    if index is None:
        return
    todos[index]["done"] = True
    save_todos(todos)  # 바뀐 내용을 바로 저장합니다.
    print(f"'{todos[index]['title']}'을(를) 완료했습니다.")


def delete_todo(todos):
    """고른 할 일을 목록에서 지웁니다."""
    index = ask_number(todos)
    if index is None:
        return
    # pop(위치): 그 위치의 항목을 꺼내면서 목록에서 지웁니다.
    removed = todos.pop(index)
    save_todos(todos)  # 바뀐 내용을 바로 저장합니다.
    print(f"'{removed['title']}'을(를) 삭제했습니다.")


def main():
    # 시작할 때 파일에서 할 일 목록을 불러옵니다. (파일이 없으면 빈 목록)
    todos = load_todos()

    # 5번(종료)을 고를 때까지 계속 반복합니다.
    while True:
        show_menu()
        choice = input("메뉴를 고르세요: ").strip()

        if choice == "1":
            show_todos(todos)
        elif choice == "2":
            add_todo(todos)
        elif choice == "3":
            complete_todo(todos)
        elif choice == "4":
            delete_todo(todos)
        elif choice == "5":
            print("프로그램을 종료합니다.")
            break  # 반복을 멈춥니다.
        elif choice == "6":
            search_todos(todos)
        else:
            print("1~6 중에서 골라 주세요.")


# 이 파일을 직접 실행했을 때만 main()을 부릅니다.
if __name__ == "__main__":
    main()

from file_handler import FileHandler
from pathlib import Path

def parse_input(q: str) -> str:
    parsed_q = []
    for word in q.split(' '):
        if '@' in word:
            file = Path(word.split('@')[1])
            if not file.exists():
                print(f"file {str(file)} does not exist")
                parsed_q.append(str(file))

            else:
                file_handler = FileHandler(file)
                parsed_q.append(file_handler.read())

        else:
            parsed_q.append(word)

    return ' '.join(parsed_q)


if __name__ == "__main__":
    parsed_q = parse_input('yo check @shashank_reddy.pdf and @LeadDataEngineer.md')
    print(parsed_q)



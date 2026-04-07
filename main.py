from parse import parse_input
from llm import LLM

def main(llm: LLM):
    try:
        q = input("> ")
        parsed_q = parse_input(q)
        while True:
            joke = llm.chat(parsed_q)
            print(joke)
            q = input("> ")
            parsed_q = parse_input(q)

            if parsed_q == '/quit' or parsed_q == '/exit':
                print(f"Exiting....")
                break

    except KeyboardInterrupt:
        print(f"Exiting....")


if __name__ == "__main__":
    model_id = "gemma4:e4b"
    llm = LLM(model_id)
    main(llm)


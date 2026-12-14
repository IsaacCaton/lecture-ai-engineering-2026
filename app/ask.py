"""第1回: Gemini に単発または会話形式で質問する。"""

import argparse

from google import genai
from google.genai import errors

from app.config import MODEL, api_error_message, get_api_key

# 講座に固有の質問。正しい答えは data/glossary.json の homework-levels にある
DEFAULT_QUESTION = "AIE2026の講座の宿題にある「3レベル」とは何ですか？"


def ask(question: str) -> str:
    client = genai.Client(api_key=get_api_key())
    response = client.models.generate_content(model=MODEL, contents=question)

    show_usage(response)

    return response.text


def show_usage(response) -> None:
    usage = response.usage_metadata
    if usage is not None:
        input_tokens = usage.prompt_token_count
        output_tokens = usage.candidates_token_count
        print(f"[tokens] 入力: {input_tokens} / 出力: {output_tokens}")


def run_chat(chat, input_fn=input) -> None:
    """同じ Gemini チャットセッションを再利用する。履歴はこの実行内のみ。"""
    while True:
        try:
            question = input_fn("質問> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if question in {"/exit", "/quit"}:
            return
        if not question:
            continue
        response = chat.send_message(question)
        print(response.text)
        show_usage(response)


def main() -> None:
    parser = argparse.ArgumentParser(description="素のLLMに質問する")
    parser.add_argument("question", nargs="?", default=DEFAULT_QUESTION)
    parser.add_argument("--chat", action="store_true", help="会話を開始する（/exit で終了）")
    args = parser.parse_args()
    if args.chat and args.question != DEFAULT_QUESTION:
        parser.error("--chat と単発の質問は同時に指定できません")

    print(f"[model] {MODEL}")
    try:
        if args.chat:
            client = genai.Client(api_key=get_api_key())
            run_chat(client.chats.create(model=MODEL))
        else:
            print(f"[質問] {args.question}\n")
            print(ask(args.question))
    except errors.APIError as e:
        print(api_error_message(e.code, e.message))
        raise SystemExit(1)


if __name__ == "__main__":
    main()

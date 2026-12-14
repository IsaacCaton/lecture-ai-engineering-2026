from types import SimpleNamespace
from unittest.mock import Mock

from app.ask import run_chat, show_usage


def test_run_chat_reuses_session_and_ignores_empty_input(capsys):
    chat = Mock()
    chat.send_message.side_effect = [
        SimpleNamespace(text="最初の応答", usage_metadata=None),
        SimpleNamespace(text="続きの応答", usage_metadata=None),
    ]
    prompts = iter(["LoRAとは？", "  ", "それの長所は？", "/exit"])
    run_chat(chat, lambda _: next(prompts))
    assert [call.args for call in chat.send_message.call_args_list] == [
        ("LoRAとは？",), ("それの長所は？",)
    ]
    assert "続きの応答" in capsys.readouterr().out


def test_run_chat_exits_on_eof():
    chat = Mock()
    run_chat(chat, Mock(side_effect=EOFError))
    chat.send_message.assert_not_called()


def test_usage_prints_input_and_output(capsys):
    usage = SimpleNamespace(prompt_token_count=12, candidates_token_count=9)
    show_usage(SimpleNamespace(usage_metadata=usage))
    assert "入力: 12 / 出力: 9" in capsys.readouterr().out

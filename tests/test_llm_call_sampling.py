from shared.llm_call import FAST_MODEL, VISION_MODEL, _sampling_kwargs


def test_sonnet_5_5_turns_thinking_off_and_sends_no_temperature():
    assert _sampling_kwargs("claude-sonnet-5-5", 0.0) == {"thinking": {"type": "between_tools"}}


def test_other_claude_5_models_send_no_temperature():
    for model in ("claude-haiku-5-5", "claude-opus-5-5", "claude-sonnet-5", "claude-fable-5-2"):
        assert _sampling_kwargs(model, 0.0) == {}


def test_older_models_keep_temperature():
    assert _sampling_kwargs("claude-sonnet-4-6", 0.0) == {"temperature": 0.0}
    assert _sampling_kwargs("claude-opus-4-8", 0.3) == {"temperature": 0.3}


def test_vision_default_is_not_retired():
    assert "4-5" not in VISION_MODEL


def test_fast_model_supports_forced_tool_choice():
    # llm_compare/llm_classify force a tool; Claude 5 models reject that.
    assert not FAST_MODEL.startswith(("claude-haiku-5", "claude-sonnet-5", "claude-opus-5"))

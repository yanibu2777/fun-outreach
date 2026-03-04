import json
import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from services.claude_service import _parse_json_response, AnalysisFailedError


class TestParseJsonResponse:
    def test_plain_json_dict(self):
        data = {"key": "value", "number": 42}
        result = _parse_json_response(json.dumps(data), "test")
        assert result == data

    def test_plain_json_list(self):
        data = [{"id": "1"}, {"id": "2"}]
        result = _parse_json_response(json.dumps(data), "test")
        assert result == data

    def test_markdown_fenced_json_stripped(self):
        data = {"personality_type": "INTJ"}
        fenced = f"```json\n{json.dumps(data)}\n```"
        result = _parse_json_response(fenced, "target_psychology")
        assert result == data

    def test_markdown_fence_no_language_tag(self):
        data = {"key": "val"}
        fenced = f"```\n{json.dumps(data)}\n```"
        result = _parse_json_response(fenced, "test")
        assert result == data

    def test_whitespace_trimmed_before_parse(self):
        data = {"x": 1}
        result = _parse_json_response(f"  \n{json.dumps(data)}\n  ", "test")
        assert result == data

    def test_malformed_json_raises_analysis_failed_error(self):
        with pytest.raises(AnalysisFailedError) as exc_info:
            _parse_json_response("{ not valid json", "target_psychology")
        assert exc_info.value.stage == "target_psychology"

    def test_empty_string_raises_analysis_failed_error(self):
        with pytest.raises(AnalysisFailedError) as exc_info:
            _parse_json_response("", "message_generation")
        assert exc_info.value.stage == "message_generation"

    def test_plain_text_raises_analysis_failed_error(self):
        with pytest.raises(AnalysisFailedError):
            _parse_json_response("I am unable to analyze this.", "sender_context")


class TestAnalysisFailedError:
    def test_to_dict_shape(self):
        err = AnalysisFailedError(stage="target_psychology", detail="decode error")
        d = err.to_dict()
        assert d["error"] == "analysis_failed"
        assert d["stage"] == "target_psychology"
        assert "message" in d

    def test_str_representation(self):
        err = AnalysisFailedError(stage="my_stage", detail="bad json")
        assert "my_stage" in str(err)


from unittest.mock import Mock, patch

import pytest
from pydantic import SecretStr

from app.core.config import settings
from app.integrations.gemini import (
    analyze_job_description,
    GeminiAnalysisError,
)
from app.schemas.job_analysis import JobAnalysisData


@pytest.fixture
def valid_analysis():
    return JobAnalysisData(
        role_title="Python Developer",
        role_category="Software Development",
        required_skills=["Python", "FastAPI"],
        preferred_skills=["PostgreSQL"],
        experience_requirement="0-1 years",
        responsibilities=["Build APIs", "Write tests"],
        employment_type="Full-time",
        work_arrangement="Remote",
        location="Remote",
        keywords=["Python", "API"],
    )


@pytest.fixture
def configured_gemini():
    with patch.object(
        settings,
        "gemini_api_key",
        SecretStr("test-api-key")
    ):
        with patch.object(
            settings,
            "gemini_model",
            "test-model"
        ):
            yield


def make_gemini_error(status_code):
    error = Exception("Mock Gemini API error")
    error.code = status_code
    return error


def test_gemini_retries_then_succeeds(
    configured_gemini,
    valid_analysis
):
    mock_interaction = Mock()
    mock_interaction.output_text = valid_analysis.model_dump_json()

    with patch(
        "app.integrations.gemini.genai.Client"
    ) as mock_client, patch(
        "app.integrations.gemini.time.sleep"
    ) as mock_sleep:

        mock_create = (
            mock_client.return_value
            .interactions.create
        )

        mock_create.side_effect = [
            make_gemini_error(503),
            mock_interaction
        ]

        result = analyze_job_description(
            "Python developer job description"
        )

        assert result.role_title == "Python Developer"
        assert mock_create.call_count == 2
        mock_sleep.assert_called_once_with(1)


def test_gemini_retry_exhaustion(configured_gemini):

    with patch(
        "app.integrations.gemini.genai.Client"
    ) as mock_client, patch(
        "app.integrations.gemini.time.sleep"
    ) as mock_sleep:

        mock_create = (
            mock_client.return_value
            .interactions.create
        )

        mock_create.side_effect = [
            make_gemini_error(503),
            make_gemini_error(503),
            make_gemini_error(503)
        ]

        with pytest.raises(GeminiAnalysisError):
            analyze_job_description(
                "Python developer job description"
            )

        assert mock_create.call_count == 3
        assert [call.args[0] for call in mock_sleep.call_args_list] == [
            1, 2
        ]


def test_gemini_does_not_retry_non_retryable_error(
    configured_gemini
):

    with patch(
        "app.integrations.gemini.genai.Client"
    ) as mock_client, patch(
        "app.integrations.gemini.time.sleep"
    ) as mock_sleep:

        mock_create = (
            mock_client.return_value
            .interactions.create
        )

        mock_create.side_effect = make_gemini_error(401)

        with pytest.raises(GeminiAnalysisError):
            analyze_job_description(
                "Python developer job description"
            )

        assert mock_create.call_count == 1
        mock_sleep.assert_not_called()

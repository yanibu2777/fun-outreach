import pytest
from pydantic import ValidationError
from models.request_models import AnalyzeRequest, validate_linkedin_url


class TestValidateLinkedInUrl:
    def test_valid_url_passes(self):
        url = validate_linkedin_url("https://linkedin.com/in/john-doe")
        assert url == "https://linkedin.com/in/john-doe"

    def test_valid_url_with_www(self):
        url = validate_linkedin_url("https://www.linkedin.com/in/john-doe")
        assert url == "https://www.linkedin.com/in/john-doe"

    def test_trailing_slash_stripped(self):
        url = validate_linkedin_url("https://linkedin.com/in/john-doe/")
        assert url == "https://linkedin.com/in/john-doe"

    def test_url_with_underscores(self):
        url = validate_linkedin_url("https://linkedin.com/in/john_doe")
        assert url == "https://linkedin.com/in/john_doe"

    def test_company_url_rejected(self):
        with pytest.raises(ValueError, match="valid LinkedIn profile URL"):
            validate_linkedin_url("https://linkedin.com/company/acme")

    def test_jobs_url_rejected(self):
        with pytest.raises(ValueError, match="valid LinkedIn profile URL"):
            validate_linkedin_url("https://linkedin.com/jobs/view/123")

    def test_plain_domain_rejected(self):
        with pytest.raises(ValueError, match="valid LinkedIn profile URL"):
            validate_linkedin_url("https://linkedin.com/")

    def test_non_linkedin_url_rejected(self):
        with pytest.raises(ValueError, match="valid LinkedIn profile URL"):
            validate_linkedin_url("https://twitter.com/in/johndoe")

    def test_http_rejected(self):
        with pytest.raises(ValueError, match="valid LinkedIn profile URL"):
            validate_linkedin_url("http://linkedin.com/in/john-doe")

    def test_empty_slug_rejected(self):
        with pytest.raises(ValueError, match="valid LinkedIn profile URL"):
            validate_linkedin_url("https://linkedin.com/in/")


class TestAnalyzeRequest:
    def test_valid_request(self):
        req = AnalyzeRequest(target_linkedin_url="https://linkedin.com/in/john-doe")
        assert req.target_linkedin_url == "https://linkedin.com/in/john-doe"

    def test_invalid_url_raises_validation_error(self):
        with pytest.raises(ValidationError):
            AnalyzeRequest(target_linkedin_url="not-a-url")

    def test_trailing_slash_normalized(self):
        req = AnalyzeRequest(target_linkedin_url="https://linkedin.com/in/john-doe/")
        assert req.target_linkedin_url == "https://linkedin.com/in/john-doe"

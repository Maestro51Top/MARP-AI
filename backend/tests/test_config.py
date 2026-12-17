from pydantic import SecretStr

from app.core.config import Settings


def test_environment_variable_loading(monkeypatch):
    monkeypatch.setenv("MARP_ENV", "testing")
    monkeypatch.setenv("AI_PROVIDER", "nvidia")
    monkeypatch.setenv("AI_MODEL", "marp-test-model")
    monkeypatch.setenv("NVIDIA_API_KEY", "FAKE_TEST_SECRET")

    settings = Settings(_env_file=None)

    assert settings.MARP_ENV == "testing"
    assert settings.AI_PROVIDER == "nvidia"
    assert settings.AI_MODEL == "marp-test-model"
    assert isinstance(settings.NVIDIA_API_KEY, SecretStr)
    assert settings.NVIDIA_API_KEY.get_secret_value() == "FAKE_TEST_SECRET"


def test_dotenv_file_loading(tmp_path, monkeypatch):
    # Remove environment variables so the temporary .env file is tested alone.
    for variable in (
        "MARP_ENV",
        "DEBUG",
        "AI_PROVIDER",
        "AI_MODEL",
        "NVIDIA_API_KEY",
    ):
        monkeypatch.delenv(variable, raising=False)

    env_file = tmp_path / ".env"
    env_file.write_text(
        "MARP_ENV=testing\n"
        "DEBUG=false\n"
        "AI_PROVIDER=nvidia\n"
        "AI_MODEL=marp-test-model\n"
        "NVIDIA_API_KEY=FAKE_DOTENV_SECRET\n",
        encoding="utf-8",
    )

    settings = Settings(_env_file=env_file)

    assert settings.MARP_ENV == "testing"
    assert settings.DEBUG is False
    assert settings.AI_PROVIDER == "nvidia"
    assert settings.AI_MODEL == "marp-test-model"
    assert settings.NVIDIA_API_KEY.get_secret_value() == "FAKE_DOTENV_SECRET"


def test_secret_is_masked():
    settings = Settings(
        _env_file=None,
        NVIDIA_API_KEY="FAKE_MASKING_SECRET",
    )

    visible_output = repr(settings) + str(settings.NVIDIA_API_KEY)

    assert "FAKE_MASKING_SECRET" not in visible_output
    assert str(settings.NVIDIA_API_KEY) == "**********"

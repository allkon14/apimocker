import pytest
import allure
from clients.users_client import UsersClient
from clients.posts_client import PostsClient
from clients.error_client import ErrorClient
from utils.logger import logger

@pytest.fixture(scope="session")
def users_client():
    """Фикстура для клиента пользователей"""
    return UsersClient()

@pytest.fixture(scope="session")
def posts_client():
    """Фикстура для клиента постов"""
    return PostsClient()

@pytest.fixture(scope="session")
def error_client():
    """Фикстура для клиента ошибок"""
    return ErrorClient()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Хук для логирования и создания скриншотов при падении теста"""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        logger.error(f"Test failed: {item.name}")
        allure.attach(
            f"Test '{item.name}' failed at step: {report.longreprtext}",
            name="Failure reason",
            attachment_type=allure.attachment_type.TEXT
        )
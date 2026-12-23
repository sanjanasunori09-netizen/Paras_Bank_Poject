import base64
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright
import pytest_html
from config import BASE_URL


_VIDEO_PATHS = {}


@pytest.fixture(scope="session")
def playwright_browser():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        yield browser
        browser.close()


@pytest.fixture
def page(playwright_browser, request):
    recordings_dir = Path("videos")
    recordings_dir.mkdir(exist_ok=True)
    context = playwright_browser.new_context(
        ignore_https_errors=True,
        record_video_dir=str(recordings_dir.resolve()),
    )
    page = context.new_page()

    try:
        page.goto(BASE_URL)
        page.wait_for_load_state("load")
        yield page
    finally:
        context.close()
        _VIDEO_PATHS[request.node.nodeid] = Path(page.video.path())


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    extra = getattr(report, "extra", [])

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")

        if page and not page.is_closed():
            screenshots_dir = Path("screenshots")
            screenshots_dir.mkdir(exist_ok=True)

            file_name = screenshots_dir / f"{item.name}.png"

            page.screenshot(path=str(file_name))

            extra.append(pytest_html.extras.image(str(file_name)))

    if extra:
        report.extra = extra


def pytest_runtest_logreport(report):
    if report.when == "teardown":
        video_path = _VIDEO_PATHS.pop(report.nodeid, None)
        if video_path is not None:
            video_content = base64.b64encode(video_path.read_bytes()).decode("ascii")
            extras = getattr(report, "extras", [])
            extras.append(
                pytest_html.extras.video(
                    video_content,
                    name="Test recording",
                    mime_type="video/webm",
                    extension="webm",
                )
            )
            report.extras = extras
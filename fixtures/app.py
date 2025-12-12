import pytest
from pywinauto.application import Application


@pytest.fixture(scope='session')
def launch_app():
    app = Application(backend="uia").start(r"Z:\AirViewSetup_8.4.2.9.eed20b5c\AirView.exe")
    yield app
    app.close()
    
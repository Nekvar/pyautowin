from pywinauto.application import Application

# Запускаем AirView
app = Application(backend="uia").start(r"Z:\AirViewSetup_8.4.2.25.edfc7a3\AirView.exe")
window = app.window(title="AirView 8.4.2.25.edfc7a3")

# Посмотреть control identifiers
# window.print_control_identifiers()

# Ждем главное окно
main_window = app.window(title="AirView 8.4.2.25.edfc7a3")
main_window.wait('exists', timeout=15)

# Кнопка "Добавить" по title и control_type
click_button_add = main_window.child_window(
    title="Добавить",
    control_type="Button"
)
click_button_add.wait('visible', timeout=5)
click_button_add.click_input()

# Жмем Ок
click_button_ok = main_window.child_window(
    title="Ок",
    control_type="Button",
    class_name="QPushButton"
)
click_button_ok.wait('visible', timeout=5)
click_button_ok.click_input()

# Открываем TabItem и переходим во вкладки Дом, Карта и т.п.
tab_control = window.child_window(
    auto_id="MainWindow.centralwidget.tabWidgetMain.qt_tabwidget_tabbar",
    control_type="Tab"
)

tab_home = tab_control.child_window(title="Дом", control_type="TabItem")
tab_home.wait('visible', timeout=5)
tab_home.click_input()

tab_map = tab_control.child_window(title="Карта", control_type="TabItem")
tab_map.wait('visible', timeout=5)
tab_map.click_input()

tab_preview = tab_control.child_window(title="Просмотр", control_type="TabItem")
tab_preview.wait('visible', timeout=5)
tab_preview.click_input()

tab_board = tab_control.child_window(title="20", control_type="TabItem")
tab_board.wait('visible', timeout=5)
tab_board.click_input()

app.kill()

# while True:


#    # Кнопка "Добавить" по title и control_type
# click_button_add = main_window.child_window(title="Добавить", control_type="Button")
# click_button_add.wait('visible', timeout=5)
# click_button_add.click_input()
#
#    # Нажимаем на расширенные настройки
# click_checkbox_advanced_settings = main_window.child_window(
#    auto_id='MainWindow.addNewBoardConnectionDialog.settingsTB',
#    class_name='QToolButton'
# )
# click_checkbox_advanced_settings.wait('visible', timeout=5)
# click_checkbox_advanced_settings.click()
#
#    # Кликаем на чекбокс "ЛВС"
# click_checkbox_lvs = main_window.child_window(
#    auto_id='MainWindow.addNewBoardConnectionDialog.scrollArea.qt_scrollarea_viewport.scrollAreaWidgetContents.frameVSKSControl.controlConnectionWidget.connTypeWidget.ethernetCB',
#    class_name='QRadioButton'
# )
# click_checkbox_lvs.wait('visible', timeout=5)
# click_checkbox_lvs.click()
#
#    # Вводим IP адрес
# ip_lvs_input = main_window.child_window(
#    auto_id="MainWindow.addNewBoardConnectionDialog.scrollArea.qt_scrollarea_viewport.scrollAreaWidgetContents.frameVSKSControl.controlConnectionWidget.swConWayLE.pageCWEthLE.boardIpEthLE",
#    class_name='QLineEdit'
# )
# ip_lvs_input.wait('visible', timeout=5)
# ip_lvs_input.set_text("127.0.0.1")
#
#    # Вводим ID устройства
# id_lvs_input = main_window.child_window(
#    auto_id="MainWindow.addNewBoardConnectionDialog.scrollArea.qt_scrollarea_viewport.scrollAreaWidgetContents.frameVSKSControl.controlConnectionWidget.swDevIDCB.pageDIDEthCB.NAME:IpAdress(boardIdEthLE)",
#    class_name="QLineEdit"
# )
# id_lvs_input.wait('visible', timeout=5)
# id_lvs_input.set_text("25")


# 3. Ждем кнопку "Закрыть" и нажимаем
# close_btn = main_window.child_window(title="Закрыть")
# close_btn.wait('visible', timeout=5)
# close_btn.click()
#
# 4. Ждем диалог "Форма"
# dialog = app.window(title="Форма")
# dialog.wait('exists', timeout=5)
#
# 4. Нажимаем "Да"
# yes_btn = dialog.child_window(title="Да")
# yes_btn.wait('visible', timeout=3)
# yes_btn.click()

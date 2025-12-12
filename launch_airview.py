from pywinauto import Application

app = Application(backend="uia").start("путь/к/AirView.exe")
window = app.window(title="AirView")

# Если элементы видны:
window.child_window(auto_id="полный.id.из.inspect").set_text("192.168.1.100")
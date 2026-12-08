from restock.gui.app import create_window


def test_main_window_opens(qtbot):
    window = create_window()
    qtbot.addWidget(window)

    window.show()

    assert window.isVisible()
    assert window.windowTitle() == "RestockPlanner"

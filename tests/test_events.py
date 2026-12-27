from input_tab import InputTab


def test_calculate_button_click_updates_result(qapp):
    widget = InputTab()
    widget.feed_combo.setCurrentText("Концентраты")
    widget.herd_spin.setValue(10)
    widget.days_spin.setValue(2)

    widget.calc_button.click()

    assert widget.need_result.value() == 100.0
    assert widget.save_button.isEnabled()
    widget.close()

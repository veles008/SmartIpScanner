"""Базовые проверки: модуль импортируется и точка входа на месте."""

import main


def test_main_is_callable() -> None:
    assert callable(main.main)

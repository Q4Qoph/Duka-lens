"""
Unit tests for bilingual UI strings and localization engine.
"""
from dukalens.ui_strings import t, UI_STRINGS


def test_ui_strings_contain_both_languages():
    assert "en" in UI_STRINGS
    assert "sw" in UI_STRINGS
    assert len(UI_STRINGS["en"]) > 20
    assert len(UI_STRINGS["sw"]) > 20


def test_translation_helper_fallback_and_format():
    # Test English default
    assert t("app_title", "en") == "DukaLens AI"
    assert t("today_revenue", "en") == "Today's Revenue"

    # Test Swahili translation
    assert t("app_title", "sw") == "DukaLens AI"
    assert t("today_revenue", "sw") == "Mauzo ya Leo"

    # Test variable interpolation
    formatted_en = t("low_stock_alert", "en", count=3)
    assert "3 product(s)" in formatted_en

    formatted_sw = t("low_stock_alert", "sw", count=3)
    assert "Bidhaa 3" in formatted_sw

    # Test unknown key fallback
    assert t("non_existent_key", "en") == "non_existent_key"

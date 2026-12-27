import pytest

from ml.schema import PRODUCT_PROFILES, resolve_product_profile


@pytest.mark.parametrize(
    ("product_name", "expected_name", "expected_code"),
    [
        ("onion", "Onion", 3),
        ("Onion", "Onion", 3),
        ("MANGO", "Mango", 4),
        (" mango ", "Mango", 4),
        ("dairy", "Dairy", 5),
        ("DAIRY", "Dairy", 5),
    ],
)
def test_new_product_profiles_resolve(product_name, expected_name, expected_code):
    profile = resolve_product_profile(product_name)

    assert profile.name == expected_name
    assert profile.code == expected_code


def test_new_product_profile_bands_are_valid():
    for key in ("onion", "mango", "dairy"):
        profile = PRODUCT_PROFILES[key]

        assert profile.temp_min_c < profile.temp_max_c
        assert profile.humidity_min_pct < profile.humidity_max_pct
        assert profile.shelf_life_hours > 0
        assert profile.heat_sensitivity > 0


def test_existing_product_profiles_still_resolve():
    assert resolve_product_profile("tomato").code == 0
    assert resolve_product_profile("potato").code == 1
    assert resolve_product_profile("leafy greens").code == 2
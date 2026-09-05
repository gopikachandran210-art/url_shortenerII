from url_shortner.services.shortener import encode


def test_base62_encode():
    assert encode(0) == "0"
    assert encode(1) == "1"
    assert encode(61) == "Z"
    assert encode(62) == "10"
    assert encode(63) == "11"
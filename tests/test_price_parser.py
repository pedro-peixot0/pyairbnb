from pyairbnb.price import _parse_price_response


def test_primary_price_wins_over_discount_and_original() -> None:
    payload = {"data": {"presentation": {"stayProductDetailPage": {"sections": {
        "sections": [{"sectionId": "BOOK_IT_SIDEBAR", "section": {
            "structuredDisplayPrice": {"primaryLine": {
                "price": "R$ 100", "discountedPrice": "R$ 90",
                "originalPrice": "R$ 110", "qualifier": "Total:"}}}}]}}}}}
    result = _parse_price_response(payload)
    assert result["main"]["price"] == "R$ 100"
    assert result["main"]["qualifier"] == "Total:"


def test_discount_and_original_are_fallbacks() -> None:
    def payload(line):
        return {"data": {"presentation": {"stayProductDetailPage": {"sections": {
            "sections": [{"sectionId": "BOOK_IT_SIDEBAR", "section": {
                "structuredDisplayPrice": {"primaryLine": line}}}]}}}}}
    assert _parse_price_response(payload({"discountedPrice": "$90", "originalPrice": "$110"}))["main"]["price"] == "$90"
    assert _parse_price_response(payload({"originalPrice": "$110"}))["main"]["price"] == "$110"

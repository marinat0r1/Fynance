from .schemas import OfferSchema


def generate_offer(prompt: str) -> OfferSchema:
    from .parser_gpt import parse_prompt_with_gpt

    parsed_data = parse_prompt_with_gpt(prompt)
    offer = OfferSchema(**parsed_data)
    return offer

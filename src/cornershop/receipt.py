from jinja2 import Environment, StrictUndefined

from .cart import Cart

_TEXT = """{{ shop }}
{% for item in cart.items -%}
{{ item.quantity }} x {{ item.name }}  {{ rupees(item.total) }}
{% endfor -%}
Total  {{ rupees(cart.total(percent_off)) }}"""


def rupees(paise: int) -> str:
    return f"Rs {paise // 100:,}.{paise % 100:02d}"


def render(cart: Cart, shop: str, percent_off: int = 0) -> str:
    template = Environment(undefined=StrictUndefined, autoescape=False).from_string(_TEXT)
    return template.render(cart=cart, shop=shop, percent_off=percent_off, rupees=rupees)

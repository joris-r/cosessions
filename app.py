from pathlib import Path

from litestar import Litestar, get
from litestar.contrib.jinja import JinjaTemplateEngine
from litestar.template.config import TemplateConfig
from litestar.response import Template

@get("/A")
async def exampleA() -> Template:
    return Template(template_name="test.html", context={"hello": "world"})

@get("/B")
async def exampleB() -> Template:
    template_string = "{{ hello }}"
    return Template(template_str=template_string, context={"hello": "world"})

app = Litestar(
    route_handlers=[exampleA, exampleB],
    template_config=TemplateConfig(
        directory=Path("templates"),
        engine=JinjaTemplateEngine,
    ),
)
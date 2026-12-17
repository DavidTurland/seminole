import argparse
import re
import textwrap
from pathlib import Path

from bs4 import BeautifulSoup
from markdownify import MarkdownConverter


ENTITY_DECLARATION = re.compile(
    r'<!ENTITY\s+([A-Za-z_:][\w:.-]*)\s+SYSTEM\s+["\']([^"\']+)["\']\s*>',
    re.IGNORECASE,
)
DOCTYPE = re.compile(
    r"<!DOCTYPE\b[^>]*\[(?:.|\n)*?\]\s*>|<!DOCTYPE\b[^>]*>",
    re.IGNORECASE,
)
ENTITY_REFERENCE = re.compile(r"&([A-Za-z_:][\w:.-]*);")


class DocBookMarkdownConverter(MarkdownConverter):
    def convert_title(self, el, text, parent_tags):
        if el.find_parent("table"):
            return ""

        level = min(len(el.find_parents("section")) + 1, 6)
        return f"\n\n{'#' * level} {text.strip()}\n\n"

    def convert_para(self, el, text, parent_tags):
        if "li" in parent_tags:
            return text.strip()
        return f"\n\n{text.strip()}\n\n"

    def convert_programlisting(self, el, text, parent_tags):
        return self._convert_code_block(el.get_text())

    def convert_screen(self, el, text, parent_tags):
        code = el.get_text().strip()
        if "para" in parent_tags:
            return self._convert_inline_code(code)
        return self._convert_code_block(code)

    def convert_xref(self, el, text, parent_tags):
        return text.strip() or el.get("linkend", "")

    def _convert_code_block(self, text):
        code = textwrap.dedent(text).strip("\n")
        fence = "`" * (max((len(run) for run in re.findall(r"`+", code)), default=0) + 3)
        return f"\n\n{fence}\n{code}\n{fence}\n\n"

    def _convert_inline_code(self, text):
        value = text.strip()
        fence = "`" * (max((len(run) for run in re.findall(r"`+", value)), default=0) + 1)
        padding = " " if value.startswith("`") or value.endswith("`") else ""
        return f"{fence}{padding}{value}{padding}{fence}"

    def convert_db_command(self, el, text, parent_tags):
        return self._convert_inline_code(text)

    def convert_computeroutput(self, el, text, parent_tags):
        return self._convert_inline_code(text)

    def convert_filename(self, el, text, parent_tags):
        return self._convert_inline_code(text)

    def convert_literal(self, el, text, parent_tags):
        return self._convert_inline_code(text)

    def convert_symbol(self, el, text, parent_tags):
        return self._convert_inline_code(text)

    def convert_userinput(self, el, text, parent_tags):
        return self._convert_inline_code(text)


def prepare_docbook(soup):
    for table in soup.find_all("table"):
        title = table.find("title", recursive=False)
        if title:
            caption = soup.new_tag("p")
            strong = soup.new_tag("strong")
            strong.string = title.get_text(" ", strip=True)
            caption.append(strong)
            table.insert_before(caption)
            title.decompose()

    for tag in soup.find_all("tgroup"):
        tag.unwrap()

    for tag in soup.find_all("colspec"):
        tag.decompose()

    for tag in soup.find_all("row"):
        tag.name = "tr"

    for tag in soup.find_all("entry"):
        tag.name = "th" if tag.find_parent("thead") else "td"

    for tag in soup.find_all("itemizedlist"):
        tag.name = "ul"

    for tag in soup.find_all("listitem"):
        tag.name = "li"

    for tag in soup.find_all("authorgroup"):
        tag.name = "ul"

    for tag in soup.find_all("author"):
        tag.name = "li"

    return soup


def expand_external_entities(source_path, sgml_content, include_stack=()):
    source_path = source_path.resolve()
    if source_path in include_stack:
        chain = " -> ".join(str(path) for path in (*include_stack, source_path))
        raise ValueError(f"Cyclic SGML entity inclusion: {chain}")

    entities = {
        name: filename
        for name, filename in ENTITY_DECLARATION.findall(sgml_content)
    }
    sgml_content = DOCTYPE.sub("", sgml_content)
    include_stack = (*include_stack, source_path)
    base_path = source_path.parent

    def include_entity(match):
        filename = entities.get(match.group(1))
        if filename is None:
            return match.group(0)

        entity_path = (base_path / filename).resolve()
        try:
            entity_path.relative_to(base_path)
        except ValueError as error:
            raise ValueError(
                f"SGML entity file must be inside {base_path}: {filename}"
            ) from error

        with entity_path.open("r", encoding="utf-8") as entity_file:
            entity_content = entity_file.read()
        return expand_external_entities(entity_path, entity_content, include_stack)

    return ENTITY_REFERENCE.sub(include_entity, sgml_content)


def main():
    parser = argparse.ArgumentParser(description="Convert DocBook-like SGML to Markdown.")
    parser.add_argument(
        "input",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("sample.sgm"),
        help="SGML input file (default: sample.sgm next to this script)",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Markdown output file (default: the input filename with a .md extension)",
    )
    args = parser.parse_args()

    input_path = args.input.resolve()
    output_path = args.output or input_path.with_suffix(".md")
    with args.input.open("r", encoding="utf-8") as source:
        sgml_content = expand_external_entities(input_path, source.read())

    # HTML treats <command> as a void element, but DocBook uses it as inline content.
    sgml_content = re.sub(
        r"(<\s*/?\s*)command(?=[\s/>])",
        r"\1db-command",
        sgml_content,
        flags=re.IGNORECASE,
    )
    soup = BeautifulSoup(sgml_content, "html.parser")

    markdown_text = DocBookMarkdownConverter(table_infer_header=False).convert_soup(
        prepare_docbook(soup)
    )
    output_path.write_text(markdown_text, encoding="utf-8")


if __name__ == "__main__":
    main()

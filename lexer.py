
import re
from dataclasses import dataclass


@dataclass
class Token:
    kind: str
    value: str
    position: int


TOKEN_PATTERN = re.compile(
    r"(?P<COMMENT>--(?=\s|$)[^\n]*|\#[^\n]*|/\*[\s\S]*?\*/)"
    r"|(?P<STRING>'(?:\\.|''|[^'\\])*')"
    r'|(?P<DOUBLE_QUOTED>"(?:\\.|""|[^"\\])*")'
    r"|(?P<IDENTIFIER>`(?:``|[^`])*`)"
    r"|(?P<NUMBER>\d+(?:\.\d+)?)"
    r"|(?P<WORD>[^\W\d]\w*)"
    r"|(?P<SPACE>\s+)"
    r"|(?P<OPERATOR><=>|>=|<=|!=|<>|:=|[=+\-*/%<>])"
    r"|(?P<SYMBOL>.)",
    re.UNICODE | re.DOTALL
)


class Lexer:
    def tokenize(self, source: str) -> list[Token]:
        tokens = []

        for match in TOKEN_PATTERN.finditer(source):
            kind = match.lastgroup
            value = match.group()

            if kind == "SYMBOL" and value in ("'", '"', "`"):
                raise SyntaxError(
                    f"Nezaključen niz ali identifikator "
                    f"na mestu {match.start()}."
                )

            tokens.append(
                Token(
                    kind=kind,
                    value=value,
                    position=match.start()
                )
            )

        return tokens
    
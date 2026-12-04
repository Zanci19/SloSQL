
import unicodedata

from lexer import Lexer
from keywords import KEYWORDS


def normalize(word: str) -> str:
    """
    Remove accents and convert to uppercase.
    IZBRIŠI and izbrisi become IZBRISI.
    """
    normalized = unicodedata.normalize("NFD", word)

    return "".join(
        char for char in normalized
        if unicodedata.category(char) != "Mn"
    ).upper()


class Translator:
    def __init__(self):
        self.lexer = Lexer()

        self.keywords = {
            normalize(key): value
            for key, value in KEYWORDS.items()
        }

        self.max_words = max(
            len(key.split())
            for key in self.keywords
        )

    def translate(self, source: str) -> str:
        tokens = self.lexer.tokenize(source)

        output = []
        i = 0

        while i < len(tokens):
            token = tokens[i]

            # preserve strings
            if token.kind != "WORD":
                output.append(token.value)
                i += 1
                continue

            words = []
            positions = []
            j = i

            # collect consecutive words and stuff
            while j < len(tokens):
                if tokens[j].kind != "WORD":
                    break

                words.append(normalize(tokens[j].value))
                positions.append(j + 1)

                if len(words) >= self.max_words:
                    break

                j += 1

                if j >= len(tokens):
                    break

                if tokens[j].kind != "SPACE":
                    break

                while (
                    j < len(tokens)
                    and tokens[j].kind == "SPACE"
                ):
                    j += 1

            matched = False

            # match the longest keyword first
            for length in range(len(words), 0, -1):
                phrase = " ".join(words[:length])

                if phrase in self.keywords:
                    output.append(self.keywords[phrase])

                    i = positions[length - 1]
                    matched = True
                    break

            if not matched:
                output.append(token.value)
                i += 1

        return "".join(output)


if __name__ == "__main__":
    translator = Translator()
    query = """
    IZBERI ime, priimek
    IZ dijaki
    KJER starost >= 18
    UREDI PO ime NARAŠČAJOČE;
    """
    print(translator.translate(query))


import getpass

from translator import Translator
from database import Database
from lexer import Lexer


VERSION = "0.1.0"


def split_statements(source):
    """
    Split statements at semicolons, except those inside
    strings, comments and quoted identifiers.
    """
    lexer = Lexer()
    tokens = lexer.tokenize(source)

    statements = []
    start = 0

    for token in tokens:
        if token.kind == "SYMBOL" and token.value == ";":
            end = token.position + 1
            statements.append(source[start:end])
            start = end

    return statements, source[start:]


def show_help():
    print("""
Ukazi SloSQL:

    .pomoc       Prikaže pomoč
    .prevod      Vklopi ali izklopi prikaz prevoda
    .pocisti     Počisti trenutno poizvedbo
    .izhod       Zapre program

Primeri:

    PRIKAŽI BAZE;
    UPORABI sola;
    PRIKAŽI TABELE;
    IZBERI * IZ dijaki;
""")


def main():
    print(f"SloSQL {VERSION}")
    print("Slovenski dialekt, povzet iz MySQL (MariaDB).")
    print("-" * 45)

    host = input("Strežnik [localhost]: ") or "localhost"
    user = input("Uporabnik [root]: ") or "root"
    password = getpass.getpass("Geslo: ")

    try:
        database = Database(
            host=host,
            user=user,
            password=password
        )

    except Exception as error:
        print(f"Povezava ni uspela: {error}")
        return

    translator = Translator()

    print("\nPovezava uspešna")
    print("Za pomoč vnesite .pomoc\n")

    buffer = ""
    show_translation = False

    try:
        while True:
            prompt = "... > " if buffer.strip() else "sloSQL> "
            line = input(prompt)

            command = line.strip().lower()

            if command == ".izhod":
                break

            if command == ".pomoc":
                show_help()
                continue

            if command == ".pocisti":
                buffer = ""
                continue

            if command == ".prevod":
                show_translation = not show_translation
                print(
                    "Prikaz prevoda:",
                    "vključen" if show_translation else "izključen"
                )
                continue

            buffer += line + "\n"

            try:
                statements, remaining = split_statements(buffer)

            except SyntaxError:
                # The user may still be entering a multiline string.
                continue

            buffer = remaining

            for statement in statements:
                if not statement.strip().strip(";").strip():
                    continue

                try:
                    query = translator.translate(statement)

                    if show_translation:
                        print(f"\nSQL: {query}\n")

                    database.execute(query)

                except Exception as error:
                    print(f"Napaka: {error}")

    except (KeyboardInterrupt, EOFError):
        print()

    finally:
        database.close()
        print("nasvidenje")


if __name__ == "__main__":
    main()

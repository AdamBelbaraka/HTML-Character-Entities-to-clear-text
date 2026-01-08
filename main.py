#!/usr/bin/env python3
import sys
from html import unescape


def html_entities_to_text(html_text: str) -> str:
    return unescape(html_text)


def main() -> None:
    try:
        if len(sys.argv) > 1:
            input_text = " ".join(sys.argv[1:]).strip()
        else:
            input_text = input("HTML text : ").strip()

        if not input_text:
            print("Clear text : ")
            return

        output = html_entities_to_text(input_text)
        print("Clear text :", output)

    except (KeyboardInterrupt, EOFError):
        print("\nAbandon.")
        sys.exit(0)


if __name__ == "__main__":
    main()

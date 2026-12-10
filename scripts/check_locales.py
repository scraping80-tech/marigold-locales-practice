"""Every language must carry every source string, translated."""
import json
import sys

LANGUAGES = ("de", "fr", "es")


def load(code):
    return json.load(open(f"locales/{code}.json"))


def main():
    source = load("en")
    failures = []
    for code in LANGUAGES:
        target = load(code)
        for key in sorted(source):
            if key not in target:
                failures.append(f'{code}.json: missing "{key}"')
            elif not target[key].strip():
                failures.append(f'{code}.json: "{key}" is empty')
            elif target[key] == source[key]:
                failures.append(f'{code}.json: "{key}" is still the English text')
        for key in sorted(target):
            if key not in source:
                failures.append(f'{code}.json: unknown "{key}"')

    if failures:
        print("Locale problems:")
        for failure in failures:
            print(f"- {failure}")
        sys.exit(1)
    print(f"All {len(LANGUAGES)} translations carry all {len(source)} strings")


if __name__ == "__main__":
    main()

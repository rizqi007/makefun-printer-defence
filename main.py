"""A printer defends its behaviour in one line."""


def entry_line():
    parts = [
        "I did not jam your report;",
        "I was holding it hostage until someone finally",
        "refilled my paper tray without sighing at me.",
    ]
    return " ".join(parts)


def main():
    line = entry_line()
    print(line)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()

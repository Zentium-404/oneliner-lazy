try:
    import os
except ImportError:
    raise SystemExit("The standard-library os module is required.") from None


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    temporary_path = os.path.join(output_dir, "entry.txt.tmp")
    output_path = os.path.join(output_dir, "entry.txt")
    text = "I'm not lazy — I'm in power-saving mode. The wake word is 'rent is due,' and it's still learning.\n"

    with open(temporary_path, "wb") as output:
        output.write(text.encode("utf-8"))
    os.chmod(temporary_path, 0o644)
    os.replace(temporary_path, output_path)


if __name__ == "__main__":
    main()

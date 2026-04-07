import os
import sys
import csv


def collect_markdown_files(base_dir):
    base_dir = os.path.abspath(base_dir)
    results = []

    for root, dirs, files in os.walk(base_dir):
        for file in files:
            if file.lower().endswith(".md"):
                full_path = os.path.join(root, file)

                # Relative path from base directory
                rel_path = os.path.relpath(full_path, base_dir)

                parts = rel_path.split(os.sep)
                filename = parts[-1]
                directories = parts[:-1]

                results.append((filename, directories))

    return results


def write_csv(output_file, header, rows):
    with open(output_file, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(header)
        writer.writerows(rows)


def write_markdown_table(output_file, header, rows):
    with open(output_file, "w", encoding="utf-8") as mdfile:
        # Header row
        mdfile.write("| " + " | ".join(header) + " |\n")
        # Separator row
        mdfile.write("| " + " | ".join(["---"] * len(header)) + " |\n")
        # Data rows
        for row in rows:
            mdfile.write("| " + " | ".join(row) + " |\n")


def main():
    if len(sys.argv) != 4:
        print("Usage: python script.py <base_directory> <output_csv> <output_markdown>")
        sys.exit(1)

    base_dir = sys.argv[1]
    output_csv = sys.argv[2]
    output_md = sys.argv[3]

    if not os.path.isdir(base_dir):
        print(f"Error: {base_dir} is not a valid directory.")
        sys.exit(1)

    data = collect_markdown_files(base_dir)

    # Determine max directory depth
    max_depth = max((len(dirs) for _, dirs in data), default=0)

    # Create header
    header = ["filename"] + [f"dir_{i+1}" for i in range(max_depth)]

    # Build rows (pad shorter paths)
    rows = []
    for filename, directories in data:
        row = [filename] + directories + [""] * (max_depth - len(directories))
        rows.append(row)

    write_csv(output_csv, header, rows)
    write_markdown_table(output_md, header, rows)

    print(f"CSV file created: {output_csv}")
    print(f"Markdown table created: {output_md}")


if __name__ == "__main__":
    main()

import os
import re

def remove_emojis_from_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Regex to match most common emojis
    emoji_pattern = re.compile(
        "["
        "\U0001f600-\U0001f64f"  # emoticons
        "\U0001f300-\U0001f5ff"  # symbols & pictographs
        "\U0001f680-\U0001f6ff"  # transport & map symbols
        "\U0001f1e0-\U0001f1ff"  # flags (iOS)
        "\U00002702-\U000027b0"
        "\U000024c2-\U0001f251"
        ""
        "]+", flags=re.UNICODE)

    new_content = emoji_pattern.sub(r'', content)

    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Removed emojis from {filepath}")

def main():
    dirs_to_check = ['Code', 'Code/views']
    for d in dirs_to_check:
        if not os.path.exists(d):
            continue
        for file in os.listdir(d):
            if file.endswith('.py'):
                filepath = os.path.join(d, file)
                remove_emojis_from_file(filepath)

if __name__ == "__main__":
    main()

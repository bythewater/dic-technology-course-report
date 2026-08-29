"""Fix ALL Chinese double quotes converted to ASCII by Write tool.
Works at byte level on Python string literals."""
import re

filepath = r"D:\cursor cc\first-cc\gen_tutorial_pdf.py"

with open(filepath, "rb") as f:
    data = f.read()

# Strategy:
# Inside Python string literals, replace patterns like:
#   Chinese-char + 0x22 + Chinese-char-start -> Chinese-char + 「 + Chinese-char-start
#   Chinese-char-end + 0x22 + Chinese-char-start (or punctuation) -> Chinese-char-end + 」 + ...
# We detect Chinese context by looking at surrounding UTF-8 sequences

result = bytearray()
i = 0
in_string = False
string_quote = None

while i < len(data):
    b = data[i]

    # Track Python string state
    if b == 0x22:  # ASCII double quote
        if not in_string:
            # Check if this looks like a Python string start (preceded by space, (, [, etc.)
            in_string = True
            string_quote = 0x22
            result.append(b)
        else:
            # Check what follows to decide if this is Chinese quote or Python string end
            next_bytes = data[i+1:i+4] if i+4 <= len(data) else data[i+1:]
            prev_bytes = data[max(0,i-4):i]

            # If followed by Chinese char start (0xE0-0xEF) AND preceded by Chinese trail byte
            is_chinese_after = len(next_bytes) > 0 and 0xE0 <= next_bytes[0] <= 0xEF
            is_chinese_before = len(prev_bytes) > 0 and 0x80 <= prev_bytes[-1] <= 0xBF

            # Also check if preceded by Chinese punctuation (0xE3 0x80 0x80-0xBF range includes )
            is_punct_before = (len(prev_bytes) >= 3 and
                             prev_bytes[-3] == 0xE3 and prev_bytes[-2] == 0x80)

            if is_chinese_before and is_chinese_after:
                # This is a Chinese opening quote: "xxx"
                result.extend(b'\xe3\x80\x8c')  #
                print(f"  Fixed opening quote at byte {i}")
            elif is_chinese_before and not is_chinese_after:
                # Could be Chinese closing quote
                # Check if next is punctuation, space, or newline
                next_is_endish = (len(next_bytes) == 0 or
                                next_bytes[0] in b'\r\n ,.;:!\xef\xbc\x8c\xe3\x80\x82')
                if next_is_endish:
                    result.extend(b'\xe3\x80\x8d')  #
                    print(f"  Fixed closing quote at byte {i}")
                else:
                    in_string = False
                    result.append(b)
            elif not is_chinese_before:
                in_string = False
                result.append(b)
            else:
                result.append(b)
    else:
        result.append(b)

    i += 1

with open(filepath, "wb") as f:
    f.write(bytes(result))

print("Done fixing quotes")

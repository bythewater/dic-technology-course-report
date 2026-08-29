"""
Fix Chinese double-quotes inside Python strings.
Strategy: scan each line, identify Python string boundaries,
then replace Chinese-context " marks inside strings with appropriate brackets.
"""
import re, unicodedata

filepath = r"D:\cursor cc\first-cc\gen_tutorial_pdf.py"

with open(filepath, "r", encoding="utf-8") as f:
    lines = f.readlines()

def is_cjk(ch):
    """Check if char is CJK or fullwidth punctuation."""
    if not ch:
        return False
    cp = ord(ch)
    return (0x4E00 <= cp <= 0x9FFF or  # CJK Unified
            0x3000 <= cp <= 0x303F or  # CJK punctuation
            0xFF00 <= cp <= 0xFFEF or  # Fullwidth forms
            0x2000 <= cp <= 0x206F or  # General punctuation
            0x3400 <= cp <= 0x4DBF)     # CJK Extension A

# Characters that should NOT be treated as CJK for our purposes
NOT_CJK_START = set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_[]{}()')

fixed_lines = []
fixes_done = 0

for line_no, line in enumerate(lines, 1):
    chars = list(line)
    i = 0
    in_py_string = False
    string_delim = None

    while i < len(chars):
        ch = chars[i]

        # Detect Python string boundaries
        if ch == '"' and not in_py_string:
            # Check if this starts a Python string (preceded by space, (, [, etc.)
            prev = chars[i-1] if i > 0 else ' '
            if prev in ' \t=,([{:\n\r':
                in_py_string = True
                string_delim = '"'
        elif ch == '"' and in_py_string:
            # Check if this ends the Python string
            next_ch = chars[i+1] if i+1 < len(chars) else '\n'
            if next_ch in ' \t,)]}:;\n\r':
                in_py_string = False
                string_delim = None
            # else: this is a quote inside the string - needs fixing

        i += 1

    # Now scan again, this time replacing quotes inside strings
    i = 0
    in_py_string = False
    new_chars = []

    while i < len(chars):
        ch = chars[i]

        if ch == '"' and not in_py_string:
            prev = chars[i-1] if i > 0 else ' '
            if prev in ' \t=,([{:\n\r':
                in_py_string = True
                new_chars.append(ch)
                i += 1
                continue
        elif ch == '"' and in_py_string:
            next_ch = chars[i+1] if i+1 < len(chars) else '\n'
            if next_ch in ' \t,)]}:;\n\r':
                in_py_string = False
                new_chars.append(ch)
                i += 1
                continue

            # This is a quote INSIDE a Python string - likely Chinese quote
            # Determine if opening or closing based on surrounding context
            prev_ch = chars[i-1] if i > 0 else ' '
            next_ch = chars[i+1] if i+1 < len(chars) else ' '

            prev_cjk = is_cjk(prev_ch)
            next_cjk = is_cjk(next_ch)
            prev_alpha = prev_ch in NOT_CJK_START
            next_alpha = next_ch in NOT_CJK_START

            if prev_cjk and next_cjk:
                # CJK on both sides - this is ambiguous
                # Check the broader context: look back for a matching opening
                # For simplicity, assume alternating pattern
                # Look backward in new_chars for the most recent 或「 without matching」
                open_count = sum(1 for c in new_chars if c == '「')
                close_count = sum(1 for c in new_chars if c == '」')
                if open_count > close_count:
                    new_chars.append('」')  # closing
                else:
                    new_chars.append('「')  # opening
                fixes_done += 1
            elif not prev_alpha and (next_cjk or next_ch in ' \t'):
                # Opening quote (non-alpha before, CJK after)
                # But wait - if next is space, it could be a closing
                if next_cjk:
                    new_chars.append('「')  # Opening
                    fixes_done += 1
                else:
                    new_chars.append(ch)  # Keep as-is
            elif prev_cjk and not next_alpha:
                # Closing quote
                new_chars.append('」')
                fixes_done += 1
            elif prev_cjk and next_cjk:
                new_chars.append('」')  # Assume closing in CJK-CJK context
                fixes_done += 1
            else:
                new_chars.append(ch)
        else:
            new_chars.append(ch)

        i += 1

    fixed_lines.append(''.join(new_chars))

with open(filepath, "w", encoding="utf-8") as f:
    f.writelines(fixed_lines)

print(f"Done - {fixes_done} fixes made")

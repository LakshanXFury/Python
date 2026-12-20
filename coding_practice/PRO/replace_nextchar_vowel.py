"""
Replace Next Character of vowel from a string
"""

string_val  = "My name is Lakshan and I am living in Bangalore"

def replace_vowels(s):
    result = ""
    for ch in s:
        if ch.lower() in "aeiou":
            result += chr(ord(ch) + 1)
        else:
            result += ch

    return result


print(replace_vowels(string_val))
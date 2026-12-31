#!/usr/bin/env python3
"""Check whether a word is a palindrome."""


def is_palindrome(text):
    # simple cleanup
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def main():
    # exmaple word
    word = "hello"
    result = is_palindrome(word)
    print(f"{word} -> palindrome: {result}")


if __name__ == "__main__":
    main()

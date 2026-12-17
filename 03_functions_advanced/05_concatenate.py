def concatenate(*args, **kwargs):
    text = "".join(args)
    for search_text, new_text in kwargs.items():
        text = text.replace(search_text, new_text)
    return text


# print(concatenate("Soft", "UNI", "Is", "Grate", "!", UNI="Uni", Grate="Great"))

# print(concatenate("I", " ", "Love", " ", "Cythons", C="P", s="", java='Java'))

def main():
    translations = {
        "hello": "hola",
        "dog": "perro",
        "cat": "gato",
        "well": "bien",
        "us": "nos",
        "nothing": "nada",
        "house": "casa",
        "time": "tiempo"
    }

    translation_keys = []
    translation_values = []

    for key, values in translations.items():
        translation_keys.append(key)
        translation_values.append(values)

    for words in translation_keys:
        Question = input(f"What is the Spanish translation for {words} ")
        needed_key = translation_values[translation_keys.index(words)]
        if Question == needed_key:
            print('That is correct!')


if __name__ == '__main__':
    main()
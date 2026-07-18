from language_utils import detect_language, translate_to_english

text = input("Enter text: ")

lang = detect_language(text)

print("Detected Language:", lang)

translated = translate_to_english(text)

print("Translated Text:", translated)
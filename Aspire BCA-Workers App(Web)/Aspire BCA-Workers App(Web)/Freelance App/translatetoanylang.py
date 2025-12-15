# # from translate import Translator
# # translator= Translator(to_lang="Hindi")
# # translation = translator.translate("Good Morning!")
# # print (translation)
# import sys
# import io

# # Set the encoding to UTF-8
# sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# # # Now you can print Malayalam text without errors
# # print(malayalam_text)

# from googletrans import Translator

# def translate_text(text, dest_language):
#     translator = Translator()
#     translated_text = translator.translate(text, dest=dest_language)
#     return translated_text.text

# def transs(text,lan):
#     # Sample English text to be translated
#     english_text = text


#     # Translating to Malayalam
#     malayalam_text = translate_text(english_text, dest_language=lan)
    
#     return malayalam_text

# out=transs("how are you","es")
# print(out)

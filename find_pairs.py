import nltk
from nltk.tokenize import word_tokenize
import pymorphy3

morph = pymorphy3.MorphAnalyzer()

def check_agreement(p1, p2):
    tag1 = p1.tag
    tag2 = p2.tag

    # Падеж
    if tag1.case != tag2.case or tag1.case is None:
        return False

    # Число
    if tag1.number != tag2.number or tag1.number is None:
        return False

    # Род 
    if tag1.number == 'sing':
        if tag1.gender != tag2.gender or tag1.gender is None:
            return False

    return True

def main():
    with open('text.txt', 'r', encoding='utf-8') as f:
        text = f.read()

    # Сегментация и токенизация 
    tokens = word_tokenize(text, language="russian")

    words = [word for word in tokens if word.isalpha()]

    print(f"{'Исходная пара':<35} | {'Пара в виде лемм'}")
    print("-" * 65)

    # Поиск пар соседних слов
    for i in range(len(words) - 1):
        word1 = words[i]
        word2 = words[i+1]

        p1 = morph.parse(word1)[0]
        p2 = morph.parse(word2)[0]

        valid_pos = ('NOUN', 'ADJF')
        if p1.tag.POS in valid_pos and p2.tag.POS in valid_pos:
            
            if check_agreement(p1, p2):
                # Лемматизация
                lemma_pair = f"{p1.normal_form} {p2.normal_form}"
                original_pair = f"{word1} {word2}"
                
                print(f"{original_pair:<35} | {lemma_pair}")

if __name__ == "__main__":
    main()


# Output
# Исходная пара                       | Пара в виде лемм
# -----------------------------------------------------------------
# моего назначения                    | мой назначение
# крестьянскими санями                | крестьянский сани
# белую тучу                          | белый туча
# мелкий снег                         | мелкий снег
# одно мгновение                      | один мгновение
# темное небо                         | тёмный небо

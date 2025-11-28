from HashTable import HashTable
import string

def main():
    hash_size = int(input("Enter hash table size: "))
    hash_table = HashTable(size=hash_size)

    text = ""

    with open("task.txt", "r", encoding="utf-8") as file:
        text = file.read()
    
    for punct in string.punctuation + "\n":
        text = text.replace(punct, " ")

    words = [word.strip().lower() for word in text.split() if word.strip()]

    for word in words:
        if word and word not in hash_table:
            hash_table.insert(word, 1)
        else:
            hash_table[word] += 1

    print("\nИсходная хеш-таблица:")
    print(hash_table)

    search_word = input("Введите слово для поиска:\n").strip().lower()
    if search_word in hash_table:
        print(f"Слово '{search_word}' найдено в хеш-таблице со значением {hash_table.get(search_word)}")
    else:
        print(f"Слово '{search_word}' не найдено в хеш-таблице")

    char = input("Введите букву для удаления слов, начинающихся с неё:\n").strip().lower()
    keys_to_delete = []
    for bucket in hash_table.table:
        for key, _ in bucket:
            if key.startswith(char):
                keys_to_delete.append(key)

    print(keys_to_delete)

    for key in keys_to_delete:
        hash_table.remove(key)

    input()
    print(f"\nХеш-таблица после удаления слов, начинающихся с '{char}':")
    print(hash_table)


if __name__ == "__main__":
    main()
    
    




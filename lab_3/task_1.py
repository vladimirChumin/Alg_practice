from HashTable import HashTable

def main():
    hash_table = HashTable()
    text = input("Enter text: ")
    for ch in text:
        if ch.islower() and ch.isalpha():
            if ch not in hash_table:
                hash_table[ch] = True

    print("Hash Table ", hash_table)

    char = input("Enter character to check: ")
    print(f"Character '{char}' exists in hash table: {char in hash_table}")
    if char in hash_table:
        print(f"Char index is {hash(char) % hash_table.size}")

if __name__ == "__main__":
    main()
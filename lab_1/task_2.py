def word_lengths(array:str, index:int) -> int:
    words = array.split()
    lengths = [len(word) for word in words]
    return lengths[index -1]

def main():
    array = input("Enter sentence:\n")
    idx = int(input("Enter index: "))
    print("Length of the word: ", word_lengths(array, idx))

if __name__ == "__main__":
    main()
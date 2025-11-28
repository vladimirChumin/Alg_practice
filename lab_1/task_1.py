def delite_positive_number(array:list) -> list:
    res = [i for i in array if float(i) < 0]
    return res

def main():
    array = list(map(float, input("Enter numbers separated by spaces: ").split()))
    result = delite_positive_number(array)
    print("List after deleting positive numbers:", result)

if __name__ == "__main__":
    main()
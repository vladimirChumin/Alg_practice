class Set:
    def __init__(self):
        self.elements = []

    def add(self, element):
        if element not in self.elements:
            self.elements.append(element)

    def remove(self, element):
        if element in self.elements:
            self.elements.remove(element)

    def contains(self, element):
        return element in self.elements

    def size(self):
        return len(self.elements)

    def __add__(self, other):
        new_set = Set()
        for element in self.elements:
            new_set.add(element)
        for element in other.elements:
            new_set.add(element)
        return new_set

    def __matmul__(self, other):
        new_set = Set()
        for element in self.elements:
            if other.contains(element):
                new_set.add(element)
        return new_set

    def __sub__(self, other):
        new_set = Set()
        for element in self.elements:
            if not other.contains(element):
                new_set.add(element)
        return new_set

    def __str__(self):
        return 'Set({' + ', '.join(map(str, self.elements)) + '})'



def main():
    set = Set()
    text = "Составить программу печати всех первых вхождений в данный текст строчных латинских букв, сохраняя их взаимный порядок."
    elements = [ch for ch in text]

    for element in elements:
        set.add(element)

    print("Resulting set:", set)

if __name__ == "__main__":
    main()
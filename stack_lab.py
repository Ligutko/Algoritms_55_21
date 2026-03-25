class StackNode:
    def __init__(self, data):
        self.data = float(data)  # Дійсне число
        self.next = None

class Stack:
    def __init__(self):
        self.head = None
        self.count = 0

    def is_empty(self):
        return self.head is None

    def push(self, data):
        """Додає елемент на вершину стеку"""
        new_node = StackNode(data)
        new_node.next = self.head
        self.head = new_node
        self.count += 1

    def pop(self):
        """Видаляє і повертає елемент з вершини стеку"""
        if self.is_empty():
            return None
        popped_data = self.head.data
        self.head = self.head.next
        self.count -= 1
        return popped_data

    def display(self):
        """Друкує стек від вершини до дна"""
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        
        if elements:
            print("Top -> " + " -> ".join(elements) + " -> Bottom")
        else:
            print("Стек порожній (Top -> Bottom)")

    def get_max(self):
        """
        Знаходить максимальний елемент стеку (Варіант 2).
        Для перегляду використовується метод pop, а елементи тимчасово зберігаються
        у додатковий стек, щоб потім відновити первісну структуру оригінального стеку.
        """
        if self.is_empty():
            return None

        temp_stack = Stack()
        max_val = float('-inf')

        # 1. Послідовно вилучаємо елементи, шукаємо максимум і кладемо в temp_stack
        while not self.is_empty():
            current_val = self.pop()
            if current_val > max_val:
                max_val = current_val
            temp_stack.push(current_val)

        # 2. Відновлюємо оригінальний стек (переміщуємо елементи з temp_stack назад)
        # Оскільки ми клали їх у temp_stack, тепер вони повернуться у правильному порядку
        while not temp_stack.is_empty():
            self.push(temp_stack.pop())

        return max_val


def test_stack():
    stack = Stack()
    
    # Створюємо стек і додаємо елементи
    values = [1.1, 5.5, 3.3, 9.9, 2.2]
    for val in values:
        stack.push(val)
        
    print("Початковий стек: ", end="")
    stack.display()
    
    max_element = stack.get_max()
    print(f"\nМаксимальний елемент стеку: {max_element}\n")
    
    print("Стек після пошуку: ", end="")
    stack.display()


if __name__ == "__main__":
    print("-" * 40)
    print("Лабораторна робота №5: Стеки і черги")
    print("-" * 40)
    test_stack()

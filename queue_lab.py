class QueueNode:
    def __init__(self, pc_name, ram):
        self.pc_name = str(pc_name)
        self.ram = float(ram)
        self.next = None

class Queue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.count = 0

    def is_empty(self):
        return self.head is None

    def enqueue(self, pc_name, ram):
        """Додає новий ПК у хвіст (tail) черги"""
        new_node = QueueNode(pc_name, ram)
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.count += 1

    def dequeue(self):
        """Видаляє і повертає дані з початку (head) черги"""
        if self.is_empty():
            return None
        
        popped_pc_name = self.head.pc_name
        popped_ram = self.head.ram
        
        self.head = self.head.next
        self.count -= 1
        
        # Якщо після видалення черга стала порожньою, хвіст теж стає None
        if self.head is None:
            self.tail = None
            
        return popped_pc_name, popped_ram

    def display(self):
        """Друкує чергу від head до tail"""
        elements = []
        current = self.head
        while current:
            # Виводимо без десяткових знаків, якщо це ціле число, або як є
            ram_display = int(current.ram) if current.ram.is_integer() else current.ram
            elements.append(f"[{current.pc_name}: {ram_display}GB]")
            current = current.next
        
        if elements:
            print("Head -> " + " -> ".join(elements) + " -> Tail")
        else:
            print("Черга порожня (Head -> Tail)")

    def calculate_total_ram(self):
        """
        Знаходить загальний обсяг ОЗП усіх комп'ютерів у черзі.
        Щоб зберегти чергу, елементи по черзі вилучаються і відразу
        додаються в кінець черги. Процес повторюється рівно count разів.
        """
        total_ram = 0.0
        size = self.count
        
        for _ in range(size):
            # Вилучаємо з початку черги
            pc_name, ram = self.dequeue()
            
            # Додаємо до загальної суми
            total_ram += ram
            
            # Повертаємо елемент у кінець черги
            self.enqueue(pc_name, ram)
            
        return total_ram


def test_queue():
    q = Queue()
    
    # Додаємо комп'ютери у чергу
    q.enqueue("Asus", 16)
    q.enqueue("Mac", 32)
    q.enqueue("Acer", 8)
    q.enqueue("Dell", 64)
    
    print("Початкова черга: ", end="")
    q.display()
    
    # Обчислюємо загальну пам'ять
    total = q.calculate_total_ram()
    total_display = int(total) if total.is_integer() else total
    print(f"\nЗагальний обсяг оперативної пам'яті (ОЗП): {total_display}GB\n")
    
    print("Черга після обчислення: ", end="")
    q.display()


if __name__ == "__main__":
    print("-" * 50)
    print("Лабораторна робота №5: Черга (Комп'ютери)")
    print("-" * 50)
    test_queue()

class Pila:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        else:
            raise IndexError("La pila está vacía, no se puede hacer pop")

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        else:
            raise IndexError("La pila está vacía, no se puede obtener el tope")

    def size(self):
        return len(self.items)


#Ejemplo
if __name__ == "__main__":
    pila = Pila()
    pila.push(10)
    pila.push(20)
    pila.push(30)

    print("Elemento en el tope:", pila.peek())  # 30
    print("Tamaño de la pila:", pila.size())    # 3

    pila.pop()
    print("Después de hacer pop, tope:", pila.peek())  # 20

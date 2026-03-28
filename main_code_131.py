import math
class Shape:
    def get_area(self):
        pass
    def get_perimeter(self):
        pass

class Triangle(Shape):
    def __init__(self, a, b, c):
        self.a = float(a)
        self.b = float(b)
        self.c = float(c)
    def is_valid(self):
        return (self.a + self.b > self.c and self.a + self.c > self.b and self.b + self.c > self.a)
    def get_perimeter(self):
        return self.a + self.b + self.c
    def get_area(self):
        if not self.is_valid():
            return 0
        p = self.get_perimeter() / 2
        value = p * (p - self.a) * (p - self.b) * (p - self.c)
        if value < 0:
            return 0
        return math.sqrt(value)

class Rectangle(Shape):
    def __init__(self, a, b):
        self.a = float(a)
        self.b = float(b)
    def get_perimeter(self):
        return 2 * (self.a + self.b)
    def get_area(self):
        return self.a * self.b

class Trapeze(Shape):
    def __init__(self, a, b, c, d):
        self.a = float(a)
        self.b = float(b)
        self.c = float(c)
        self.d = float(d)
    def get_perimeter(self):
        return self.a + self.b + self.c + self.d
    def get_area(self):
        if self.a == self.b:
            return 0
        try:
            x = ((self.a - self.b) ** 2 + self.c ** 2 - self.d ** 2) / (2 * abs(self.a - self.b))
            value = self.c ** 2 - x ** 2
            if value < 0:
                return 0
            height = math.sqrt(value)
            return ((self.a + self.b) / 2) * height
        except ZeroDivisionError:
            return 0

class Parallelogram(Shape):
    def __init__(self, a, b, h):
        self.a = float(a)
        self.b = float(b)
        self.h = float(h)
    def get_perimeter(self):
        return 2 * (self.a + self.b)
    def get_area(self):
        return self.a * self.h

class Circle(Shape):
    def __init__(self, r):
        self.r = float(r)
    def get_perimeter(self):
        return 2 * math.pi * self.r
    def get_area(self):
        return math.pi * (self.r ** 2)

def process_shapes_from_file(filename):
    shape_classes = {
        "Triangle": Triangle,
        "Rectangle": Rectangle,
        "Trapeze": Trapeze,
        "Parallelogram": Parallelogram,
        "Circle": Circle
    }
    shapes_list = []
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                parts = line.split()
                if not parts:
                    continue
                shape_name = parts[0]
                params = parts[1:]
                if shape_name in shape_classes:
                    try:
                        shape_obj = shape_classes[shape_name](*params)
                        shapes_list.append((shape_name, shape_obj))
                    except Exception:
                        continue
    except FileNotFoundError:
        print(f"Помилка: Файл {filename} не знайдено.")
        return
    if not shapes_list:
        print("Файл порожній або не містить коректних даних.")
        return
    max_area_shape = shapes_list[0]
    max_perimeter_shape = shapes_list[0]
    for name, shape in shapes_list:
        if shape.get_area() > max_area_shape[1].get_area():
            max_area_shape = (name, shape)
        if shape.get_perimeter() > max_perimeter_shape[1].get_perimeter():
            max_perimeter_shape = (name, shape)
    print(f"\n--- Аналіз файлу {filename} ---")
    print("Фігура з найбільшою площею:")
    print(f"- {max_area_shape[0]}, Площа: {max_area_shape[1].get_area():.2f}")
    print("Фігура з найбільшим периметром:")
    print(f"- {max_perimeter_shape[0]}, Периметр: {max_perimeter_shape[1].get_perimeter():.2f}")

if __name__ == "__main__":
    process_shapes_from_file("input01.txt")
    # process_shapes_from_file("input02.txt")
    # process_shapes_from_file("input03.txt")

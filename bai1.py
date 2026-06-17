"""
Lỗi

1. Tại sao lỗi AttributeError xảy ra?
Trong lớp Warrior, hàm __init__ chỉ có:
    self.bonus_armor = bonus_armor
mà không gọi:
    super().__init__(name, hp, attack_power)
nên các thuộc tính:
    - name
    - hp
    - attack_power

không được tạo ra.

Khi chương trình chạy:

    print(w1.name)

Python không tìm thấy thuộc tính name trong object Warrior
=> phát sinh:

    AttributeError: 'Warrior' object has no attribute 'name'


2. Nếu không dùng super() thì sao?
Có thể gọi trực tiếp hàm khởi tạo của lớp cha:
    Character.__init__(self, name, hp, attack_power)


3. Nếu sửa lỗi super() nhưng chưa viết __gt__ thì sao?
Dòng:
    if w1 > w2:
sẽ gây lỗi:
    TypeError:
    '>' not supported between instances of
    'Warrior' and 'Warrior'
Vì Python không biết tiêu chí nào để so sánh
2 object Warrior.

"""

# code sửa


class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power


class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor

    def __gt__(self, other):
        return self.get_total_power() > other.get_total_power()


w1 = Warrior("Arthur", 1000, 150, 50)
w2 = Warrior("Lancelot", 900, 180, 10)

print(f"Chiến binh {w1.name} xuất trận!")

if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!")
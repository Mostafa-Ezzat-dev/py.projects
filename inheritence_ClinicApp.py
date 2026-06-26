# 1. الكلاس الأب (العام)
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def eat(self):
        print(f"{self.name} is eating now.")

# -------------------------------------------------------------
# 2. الكلاس الابن (الخاص بالكلاب) يرث من Animal
class Dog(Animal):
    def __init__(self, name, age, breed):
        # استدعاء دالة بناء الأب لتخزين الاسم والعمر
        super().__init__(name, age)
        # إضافة خاصية جديدة خاصة بالكلاب فقط
        self.breed = breed
        
    # فعل خاص بالكلاب فقط
    def bark(self):
        print(f"{self.name} is barking! (Woof Woof)")

# -------------------------------------------------------------
# 3. الكلاس الابن (الخاص بالقطط) يرث أيضاً من Animal
class Cat(Animal):
    def __init__(self, name, age, color):
        super().__init__(name, age)
        # إضافة خاصية جديدة خاصة بالقطط فقط
        self.color = color
        
    # فعل خاص بالقطط فقط
    def meow(self):
        print(f"{self.name} is meowing! (Meow)")

# -------------------------------------------------------------
# 4. تجربة الكائنات

dog1 = Dog(name="Rex", age=4, breed="German Shepherd")
cat1 = Cat(name="Lucy", age=2, color="White")

# الكلب والقطة يستطيعان استخدام الدالة المشتركة من الأب
dog1.eat()  # المخرج: Rex is eating now.
cat1.eat()  # المخرج: Lucy is eating now.

# الكلب والقطة يستدعيان دوالهما الخاصة
dog1.bark() # المخرج: Rex is barking! (Woof Woof)
cat1.meow() # المخرج: Lucy is meowing! (Meow)

# ملاحظة: لو حاولت تشغيل cat1.bark() سيعطيك بايثون خطأ فوراً!
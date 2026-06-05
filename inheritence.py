'''one class properties inherit to another properties'''
class animal:
    def sound(self):
        print('animal make sound')
class dog(animal):
    def bark(self):
        print('bark')
d=dog()
d.bark()
d.sound()
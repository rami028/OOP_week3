class A:
    def hello(self):
        print("Hello from A")
class B(A):
    def hello(self):
        print("Hello from B")
        super().hello()
class C(A):
    def hello(self):
        print("Hello from C")
        super().hello()

class D(B, C):
    def hello(self):
        print("Hello from D")
        super().hello

class E(C):
    def hello(self):
        print("Hello from C")
        super().hello

class F(B, E):
    def hello(self):
        print("Hello from F")
        super().hello

"""
class G(B, F):
    def hello(self):
        print("Hello from G")
        super().hello
"""

print(F.mro())
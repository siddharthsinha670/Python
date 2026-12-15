class number:
    def largest(self,a,b,c):
        if a>= b and a>=c:
            return f"A is largest number = {a}"
        elif b >= a and b >= c:
            return f"B is largest nunber = {b}"
        else:
            return f"C is largest number = {c}"

obj = number()
print(obj.largest(2,3,4))
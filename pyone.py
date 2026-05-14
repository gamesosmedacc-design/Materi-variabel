## Variables
# "variables" adalah sebuah wadah untuk menyimpan data. Python tidak punya sebuah command khusus untuk  mendeklarasikan variable.
# Contoh: 

x = 10 
print(x)

# x adalah variablenya atau wadahnya, 10 adalah data yang disimpan di dalam variabel x
# Variable sangat sensitif, jadi x dan X adalah dua variabel yang berbeda
# contoh :

a = 4 # jika di print(a) maka akan menampilkan 4
A = "MR.H" # jika di print(A) maka akan menampilkan MR.H

# a tidak akan di timpa oleh A, karena a dan A adalah dua variabel yang berbeda

""" --- RULES OF VARIABLES IN PYTHON ---
1. Variable harus dimulai dengan huruf atau underscore (_)
2. Variable tidak boleh dimulai dengan angka
3. Variable hanya boleh berisi karakter alfanumerik dan underscore (A-z, 0-9, _)
4. Variable bersifat case-sensitive (x dan X adalah variabel yang berbeda)
5. Variable tidak boleh menggunakan keyword yang sudah ada di Python (seperti if, for, while, dll)
"""

# Nama variabel yang legal
""" 
myvar = "john"
my_var = "john"
_my_var = "john"
myVar = "john"
MYVAR = "john"
myvar2 = "john"
"""

# Nama variabel yang ilegal
"""
2myvar ="john"
my-var = "john"
my var = "john"
"""

print("\n")
## --- Assigning Multiple Values
# Python memungkinkan kita untuk menetapkan beberapa variabel dalam satu baris
# contoh :

x, y, z = "Orange", "Banana", "Cherry"
print(x) # akan menampilkan orange
print(y) # akan menampilkan banana
print(z) # akan menampilkan cherry

# Pastikan jumlah variabel sama dengan jumlah nilai yang akan di tetapkan, jika tidak maka akan terjadi error

print("\n")
## ---satu nilai untuk beberapa variabel
# Jika kita ingin menetapkan nilai yang sama untuk beberapa variabel, kita dapat melakukannya dalam satu baris
# contoh :

x = y = z = "Orange"
print(x) # akan menampilkan orange
print(y) # akan menampilkan orange
print(z) # akan menampilkan orange

print("\n")
## --- Unpacking sebuah koleksi
""" 
Jika kita memiliki sebuah koleksi (seperti list atau tuple) dengan jumlah item yang sama
dengan jumlah variabel yang ingin kita tetapkan, kita dapat melakukan unpacking koleksi tersebut ke dalam variabel.
Python memungkinkan kita untuk melakukan unpacking pada list, tuple, dan set. ini disebut --- unpacking """

# contoh :
fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
print(x) # akan menampilkan apple
print(y) # akan menampilkan banana
print(z) # akan menampilkan cherry  

print("\n")
## --- Global Variables
""" 
Variabel yang dibuat di luar fungsi disebut variabel global dan dapat diakses di dalam fungsi. 
Global variabel dapat digunakan oleh semua program, baik di dalam fungsi maupun di luar fungsi.
"""

# contoh :
x = "awesome"
def myfunc():
    print("Python is " + x)
myfunc() # akan menampilkan Python is awesome

"""
jika kamu membuat variabel dengan nama yang sama di dalam fungsi,
maka variabel tersebut akan menjadi variabel lokal dan hanya dapat diakses di dalam fungsi tersebut.
Global variabel dengan nama yang sama akan tetap tidak berubah di luar fungsi, global dan nilai yang sebenarnya.
"""

print("\n")
# contoh :
x = "awesome"
def myfunc():
    x = "fantastic"
    print("Python is " + x)
myfunc() # akan menampilkan Python is fantastic
print("Python is " + x) # akan menampilkan Python is awesome

## --- The global Keyword
"""
biasanya, ketika kamu membuat variabel  dalam function, variabel tersebut akan menjadi variabel lokal, dan hanya dapat digunakan didalam function tersebut.
untuk membuat variabel global di dalam function, kamu dapat menggunakan keyword global.
"""

print("\n")
# contoh :
def myfunc():
    global x
    x = "fantastic"
myfunc()
print("Python is " + x) # akan menampilkan Python is fantastic

"""
juga, gunakan keyword global jika kamu ingin mengubah nilai variabel global di dalam function.
"""

# contoh :
x = "awesome" # akan di timpa oleh function myfunc menjadi fantastic
def myfunc():
    global x
    x = "fantastic" 
myfunc()
print("Python is " + x) # akan menampilkan Python is fantastic


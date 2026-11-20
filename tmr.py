#tuple
import time
t = (5,6,7,4,3,2)
print("Processing...")
time.sleep(2)
print(t)
select = int(input("Select an index (0-5): "))
time.sleep(2)
prinnt("You selected index", select)
time.sleep(2)
print(t[select])


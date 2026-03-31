import random
number=random.randint(147,248)
while True:
  guess=int(input("Таах тоо(147,248):"))
  if guess == 245: 
    print("Зөв")
    break
  elif guess <248:
    print("Бага байна")
  else:
    print("Их байна")
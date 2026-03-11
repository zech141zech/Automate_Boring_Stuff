def spam():
    global eggs
    eggs = 'spam'

eggs = 'global'

print(eggs) # Prints 'spam'
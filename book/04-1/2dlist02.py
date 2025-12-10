list_of_list = [
    [1,2,3],
    [4,5,6,7],
    [8,9]
]

for items in list_of_list :
    for item in items:
        print(items)


# items -- 1회
items = [1,2,3]

# item -- 1회
item = 1
print(items) #==> [1,2,3]

# item -- 2회
item = 2
print(items) #==> [1,2,3]

# item -- 3회
item = 3
print(items) #==> [1,2,3]
#============================================

# items -- 2회
items = [4,5,6,7]

# item -- 1회
item = 4
print(items) #==> [4,5,6,7]

# item -- 2회
item = 5
print(items) #==> [4,5,6,7]


# item -- 3회
item = 6
print(items) #==> [4,5,6,7]


# item -- 4회
item = 7
print(items) #==> [4,5,6,7]


#============================================

# items -- 3회
items # = [8,9]

# item -- 1회
item = 8
print(items) #==> [8, 9]

# item -- 2회
item = 9
print(items) #==> [8, 9]



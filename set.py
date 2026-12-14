collection={1,2,3,4,2,2,"hello","world"}
print(collection)
print(type(collection))
#when we use set even in len duplicate value does not count
print(len(collection))
collection.add(69)
print(collection)
collection.remove(2)
print(collection)
collection.clear()
print(len(collection))
set={1,5,6,7,7,2}
#any random will get pop
print(set.pop())

set1={1,2,3}
set2={3,4,5}
print(set1.union(set2))
print(set1.intersection(set2))


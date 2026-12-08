with open("inputs/day02.txt") as f:
    input_text = f.read()

# hash map of position 

from collections import Counter

h = {
    "r": 0,
    "o": 1,
    "y": 2, 
    "g": 3,
    "b": 4,
    "v": 5
}

# prev = 0 
# length = 0 
# for ch in input_text: 
#     curr = h[ch]
#     diff = abs(prev - curr)
#     if prev < curr: 
#         # add the difference
#         length += diff
#     else: 
#         # add the total - diff
#         length += len(h) - diff 

#     prev = curr 

# print(length) 

c = Counter(input_text)

prev = 0 
length = 0 
while c: 
    max_dist = 0 
    max_key = None 
    for ch in c.keys():
        curr = h[ch]
        if prev < curr: 
            dist = curr - prev 
        else: 
            dist = len(h) - (prev - curr)
        if dist >= max_dist: 
            max_dist = dist 
            max_key = ch 
    
    # obtained maximum, update c 
    c[max_key] -= 1 
    if c[max_key] <= 0: 
        del c[max_key]
    length += max_dist 
    prev = h[max_key]

print(length)




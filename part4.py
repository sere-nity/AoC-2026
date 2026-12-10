with open("inputs/day04.txt") as f: 
    input_text = f.read() 

lines = input_text.splitlines()

from collections import defaultdict

def min_length(barcode): 
    # check if it works for length 1...n and return the first one that works 
    for k in range(1, len(barcode)+1): 

        group = defaultdict(list) 

        # group by index i, i + k, i + 2k etc for all is 
        for i in range(len(barcode)): 
            key = i % k 
            # print(i, k, key)
            group[key+1].append(barcode[i])
        
        # print(group)

        valid = True 

        # for each group, there should be k different groups 
        for k, l in group.items(): 
            # one invalid group invalidates this k arrangement 
            if len(set(l)) == 2 and "?" not in set(l) or len(set(l)) > 2: 
                    valid &= False
                    break 
            
            
        if valid: 
            return k 
    
    return k 
   

# count = 0 
# for line in lines: 
#     print(line)
#     count += min_length(line)
# print(count)


# Part 2
print(min_length(input_text.replace("\n", "")))




# r: 1, g: 1, b: 

# the repeated part MUST start at the beginning 

# non-question mark version 

# keep adding characters until we hit a repeat, so rgb 
# but then how to check for this repetition, add to a temp buffer
# once it equals the length of prev, check for exact match. 
# if not match then add onto prev and conitnue 
# if match ,exist early we've found the repeat 

# for question marks 





# LC smallest repeating subsequence? 
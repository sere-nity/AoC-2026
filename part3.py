with open("inputs/day03.txt") as f: 
    input_text = f.read() 


grid = input_text.splitlines()

n = len(grid[0])
count = 0 

# k = length of the square to look for 
# for k in range(2, n+1): 
#     # for each position 
#     positions = (n - k + 1)
#     print(positions, count)
#     for r in range(positions): 
#         for c in range(positions): 
#             if grid[r][c] == "#" and grid[r+k-1][c] == "#" and grid[r][c+k-1] == "#" and grid[r+k-1][c+k-1] == "#": 
#                 count += 1 


# print(count)

# rotated squares: left corner + 1,  right corner + 1 (c), bottom right -1 (r), bottom left -1 (c) 
# how many times? +1, +2, +n-1 
for k in range(2, n+1): 
    # for each position 
    positions = (n - k + 1)
    for r in range(positions): 
        for c in range(positions): 

            for i in range(0, k-1):
                if grid[r][c+i] == "#" and grid[r+k-1-i][c] == "#" and grid[r+i][c+k-1] == "#" and grid[r+k-1][c+k-1-i] == "#": 
                    count += 1 

print(count)
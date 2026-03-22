# Step 2: Take playlist input
playlist = []

n = int(input("Enter number of songs: "))

for i in range(n):
    song = input(f"Enter song {i+1}: ")
    playlist.append(song)

print("\nYour Playlist:")
print(playlist)


# Step 3: Your duplicate logic
def containsNearbyDuplicate(nums, k):
    num_indices = {}
    
    for i, num in enumerate(nums):
        if num in num_indices:
            if i - num_indices[num] <= k:
                return True
        num_indices[num] = i
    
    return False


# Ask user for k value
k = int(input("\nEnter max allowed distance (k): "))

# Check result
result = containsNearbyDuplicate(playlist, k)

if result:
    print("⚠️ Playlist has repeated songs too close!")
else:
    print("✅ Playlist is good (no nearby repeats)")
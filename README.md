# 🎵 Playlist Filter App

A simple Python project that detects **repeated songs occurring too close to each other** in a playlist, helping improve user listening experience.

---

##  Project Idea

In music apps, repeating the same song within a short interval leads to a poor user experience 

This project solves that problem by checking:

> "Does the same song appear again within `k` distance?"

---

## Core Concept

The project uses a dictionary (hash map) to:

* Store the last seen index of each song
* Check if the same song appears again within a given distance `k`

---

##  Project Structure

playlist-filter/
│── main.py
│── README.md

---

##  How to Run

1. Open the project in VS Code
2. Open terminal
3. Run:

```bash
python main.py
```

---

##  Example Input

```
Enter number of songs: 3
Enter song 1: songA
Enter song 2: songB
Enter song 3: songA
Enter max allowed distance (k): 2
```

---

##  Example Output

```
 Playlist has repeated songs too close!
```

---

##  Code Logic

```python
def containsNearbyDuplicate(nums, k):
    num_indices = {}
    
    for i, num in enumerate(nums):
        if num in num_indices:
            if i - num_indices[num] <= k:
                return True
        num_indices[num] = i
    
    return False
```

---

##  Real-World Applications

* Music streaming apps (avoid song repetition)
* Security systems (detect repeated actions)
* Fraud detection (duplicate transactions)
* Inventory systems (duplicate scans)

---

##  Future Improvements

* Automatically remove repeated songs
* Shuffle playlist intelligently
* Build a simple UI (Streamlit / Web app)
* Save playlists to file


---

##  If you like this project

Give it a star ⭐ and share it!

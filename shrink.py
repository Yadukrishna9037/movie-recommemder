import pickle
import numpy as np

# 1. Load the heavy file
print("Loading large file...")
similarity = pickle.load(open('similarity.pkl', 'rb'))

# 2. Convert to smaller precision (Float16)
# This reduces size by 75%
print("Compressing...")
similarity = similarity.astype('float16')

# 3. Save it back as the same name
print("Saving smaller file...")
pickle.dump(similarity, open('similarity.pkl', 'wb'))
print("Done! File is now much smaller.")
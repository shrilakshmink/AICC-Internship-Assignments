# KNN in Real Life: Netflix Recommendations

## Overview
K-Nearest Neighbors (KNN) is a simple algorithm that finds similar items based on distance or similarity. It is widely used in recommendation systems.

---

## Netflix-like Recommendation System

Netflix recommends movies based on user preferences.

### How KNN Works:
- Each movie is represented using features (genre, rating, etc.)
- Similarity is calculated between movies or users
- The system recommends movies that are closest (most similar)

---

## Example

Assume we have 3 movies with ratings:

| Movie | Action | Romance |
|------|--------|---------|
| A    | 5      | 1       |
| B    | 4      | 2       |
| C    | 1      | 5       |

User likes Movie A.

### Step:
- Calculate similarity with other movies

Distance:
- A → B → similar (close values)
- A → C → very different

### Result:
Recommend Movie B

---

## Key Idea

KNN finds the "nearest neighbors" based on similarity and recommends them.

---

## Conclusion

KNN is simple and effective for recommendation systems like Netflix.  
It helps suggest items based on user preferences and similarity.
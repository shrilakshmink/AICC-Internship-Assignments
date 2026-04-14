# Title: Customer Segmentation using K-Means
# Description: Group customers based on income and spending score

import numpy as np
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

def main():
    # Sample dataset: [Annual Income, Spending Score]
    data = np.array([
        [15, 39], [16, 81], [17, 6], [18, 77], [19, 40],
        [20, 76], [21, 6], [22, 94], [23, 3], [24, 72]
    ])

    # Apply K-Means
    kmeans = KMeans(n_clusters=3, random_state=42)
    kmeans.fit(data)

    labels = kmeans.labels_
    centers = kmeans.cluster_centers_

    print("\nCustomer Segmentation Results:\n")
    for i, point in enumerate(data):
        print(f"Customer {i+1} (Income={point[0]}, Score={point[1]}) → Group {labels[i]}")

    # Plot
    plt.scatter(data[:, 0], data[:, 1], c=labels)
    plt.scatter(centers[:, 0], centers[:, 1], c='red', marker='X', s=200)
    plt.xlabel("Annual Income")
    plt.ylabel("Spending Score")
    plt.title("Customer Segmentation using K-Means")
    plt.show()

if __name__ == "__main__":
    main()
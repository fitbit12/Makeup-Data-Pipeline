points = [[2,3], [3,4], [3, 3], [8, 7], [9, 6], [8, 6]]
names = ['A', 'B', 'C', 'D', 'E', 'F']
def euclidean_distance(point, centroid):
    d = ((point[0] - centroid[0]) ** 2 + (point[1] - centroid[1]) ** 2) ** 0.5
    return d
def single_linkage(group1, group2):
    min_distance = float('inf')
    for i in group1:
        for j in group2:
            d = euclidean_distance(points[i], points[j])
            if d < min_distance:
                min_distance = d
    return min_distance
def find_closest(clusters):
    min_distance = float('inf')
    pair = (0, 1)
    for i in range(len(clusters)):
        for j in range(i + 1, len(clusters)):
            d = single_linkage(clusters[i], clusters[j])
            if d < min_distance:
                min_distance = d
                pair = (i, j)
    return pair, min_distance
def merge_clusters(clusters, i, j):
    merged = clusters[i] + clusters[j]
    new_clusters = []
    for k in range(len(clusters)):
        if k != i and k != j:
            new_clusters.append(clusters[k])
    new_clusters.append(merged)
    return new_clusters
clusters = [[i] for i in range(len(points))]
step = 1
while len(clusters) > 1:
    (i, j), dist = find_closest(clusters)
    print("Step", step)
    print("Merge:", [names[x] for x in clusters[i]], "and", [names[x] for x in clusters[j]])
    print("Distance:", round(dist,2))

    clusters = merge_clusters(clusters, i, j)
    print("Clusters:", [[names[x] for x in c] for c in clusters])
    print()
    step += 1

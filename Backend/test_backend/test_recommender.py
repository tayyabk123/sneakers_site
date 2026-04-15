from recommender import recommend_trainers

preferences = {
    "brand": "Nike",
    "budget": "100_200",
    "gender": "Women",
    "popular": "yes"
}

results = recommend_trainers(preferences)

print("Recommended trainers:")
for item in results:
    print(item)


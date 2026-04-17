import pandas as pd

# load the dataset
df = pd.read_csv("data/streetwear.csv")

# makes the column names easier to work with by converting to lowercase
df.columns = [col.strip().lower() for col in df.columns]

# Print columns to check them
print("Dataset columns:", df.columns.tolist())

# fill in the missing values
for col in df.columns:
    df[col] = df[col].fillna("")

# change price column to numbers
if "unit price ($)" in df.columns:
    df["unit price ($)"] = pd.to_numeric(df["unit price ($)"], errors="coerce").fillna(0)

# score based on how well the product matches the users budget
def budget_match(user_budget, price):
    if user_budget == "under_100" and price < 100:
        return 3
    if user_budget == "100_200" and 100 <= price <= 200:
        return 3
    if user_budget == "200_plus" and price > 200:
        return 3
    return 0

# output depends on product chosen by user
def product_type_match(user_product_type, product_type):
    if str(user_product_type).lower() == str(product_type).lower():
        return 3
    return 0

def category_match(user_category, product_category):
    if str(user_category).lower() == str(product_category).lower():
        return 3
    return 0

# score each row on how well it matches users preference
def calculate_score(row, preferences):
    score = 0

    # match the brand
    brand = str(row.get("brand", ""))
    if brand.lower() == preferences["brand"].lower():
        score += 3

    # match budget
    if "unit price ($)" in row:
        score += budget_match(preferences["budget"], row["unit price ($)"])

    # match gender
    if "gender" in row:
        if str(row["gender"]).lower() == preferences["gender"].lower():
            score += 2

    # match popularity
    if "category" in row:
        score += category_match(preferences["category"], row["category"])

    return score

# main function to recommend trainers based on user preferences
def recommend_products(preferences, top_n=3):
    working_df = df.copy()

    print("Rows before scoring:", len(working_df))

    # adding a score to each row
    working_df["score"] = working_df.apply(
        lambda row: calculate_score(row, preferences), axis=1)
    

    # sort by the best score first
    working_df = working_df.sort_values(by="score", ascending=False)

    # get top matches
    results = working_df.head(top_n)

    output = []

    for _, row in results.iterrows():
        output.append({
            "product": row.get("product type", "Unknown Product"),
            "product_type": row.get("product type", ""),
            "brand": row.get("brand", ""),
            "gender": row.get("gender", ""),
            "price": row.get("unit price ($)", ""),
            "quantity": row.get("quantity", ""),
            "country": row.get("country", ""),
            "category": row.get("category", ""),
            "score": row.get("score", 0)
        })

    return output
import pandas as pd

# load the dataset
df = pd.read_csv("data/sneakers.csv")

# makes the column names easier to work with by converting to lowercase
df.columns = [col.strip().lower() for col in df.columns]

# Print columns to check them
print("Dataset columns:", df.columns.tolist())

# filter so its only sneakers
if "product type" in df.columns:
    print("product types before filtering:", df["product type"].astype(str).unique())
    df["product type"] = df["product type"].astype(str).str.strip().str.lower()
    df = df[df["product type"] == "sneakers"]
    print("Rows after sneaker filter:", len(df))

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

# if the user wants popular trainers output all trainers that are currently popular
def popularity_match(wants_popular, quantity):
    try:
        quantity = float(quantity)
    except:
        quantity = 0

    if wants_popular == "yes":
        if quantity >= 5:
            return 3
        elif quantity >= 2:
            return 2
        else:
            return 1
    else:
        return 1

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
    if "quantity" in row:
        score += popularity_match(preferences["popular"], row["quantity"])

    return score

# main function to recommend trainers based on user preferences
def recommend_trainers(preferences, top_n=3):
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
            "product": row.get("product name", "Unknown Trainer"),
            "brand": row.get("brand", ""),
            "gender": row.get("gender", ""),
            "price": row.get("unit price ($)", ""),
            "quantity": row.get("quantity", ""),
            "country": row.get("country", ""),
            "category": row.get("category", ""),
            "score": row.get("score", 0)
        })

    return output
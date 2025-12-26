import pandas as pd

def rank_destinations(source_city, max_distance=700):
    # Step 1: dataset load
    df = pd.read_csv("travel_dataset.csv")

    # Step 2: sirf nearby places lo
    df = df[df["Distance_km"] <= max_distance]

    # Step 3: scoring (normalize)
    df["distance_score"] = 1 - (df["Distance_km"] / df["Distance_km"].max())
    df["rating_score"] = df["Rating"] / 5
    df["popularity_score"] = df["Popularity"] / 100

    # Step 4: final weighted score
    df["final_score"] = (
        0.4 * df["distance_score"] +
        0.4 * df["rating_score"] +
        0.2 * df["popularity_score"]
    )

    # Step 5: ranking
    ranked = df.sort_values(by="final_score", ascending=False)

    print(f"\nTop Weekend Getaways from {source_city}:\n")
    print(ranked[["Place", "State", "Distance_km", "Rating", "final_score"]].head(5))


# Step 6: sample run
if __name__ == "__main__":
    rank_destinations("Delhi")
    rank_destinations("Kolkata")
    rank_destinations("Mumbai")

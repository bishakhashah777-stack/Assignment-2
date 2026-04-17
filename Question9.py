movies = {}

for i in range(1, 4):
    print(f"\nEnter details for Movie {i}:")
    
    title = input("Title: ").strip()
    director = input("Director: ").strip()
    year = input("Release Year: ").strip()
    rating = input("Rating: ").strip()

    movies[title] = {
        "Director": director,
        "Year": year,
        "Rating": rating
    }

print("\n" + "="*60)
print(f"{'TITLE':<20} {'DIRECTOR':<20} {'YEAR':<10} {'RATING'}")
print("-"*60)

for title, info in movies.items():
    print(f"{title:<20} {info['Director']:<20} {info['Year']:<10} {info['Rating']}")

print("="*60)
import requests
import matplotlib.pyplot as plt

# 1. Fetch data from the API
url = "https://dummyjson.com/users?limit=8"
response = requests.get(url)

if response.status_code != 200:
    print(f"Failed to fetch data. Status code: {response.status_code}")
    exit()

data = response.json()
users = data.get("users", [])

# 2. get student names and scores
names = [user["firstName"] for user in users]
scores = [user["weight"] for user in users]  # Stand-in numeric score

# 3. calculate the average score
avg_score = sum(scores) / len(scores)
print(f"Average Score: {avg_score:.2f}")

# 4. create the bar chart
plt.bar(names, scores, color="skyblue")
plt.axhline(avg_score, color="red", linestyle="--", label=f"Average: {avg_score:.2f}")

plt.xlabel("Students")
plt.ylabel("Scores")
plt.title("Student Test Scores")
plt.legend()

# display the chart
plt.show()
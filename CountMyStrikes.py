import requests

BASE_URL = "https://api-public.cs-prod.leetify.com"

endpoint = "v3/profile"

player = input("Enter your SteamID64:")

url = f"{BASE_URL}/{endpoint}?steam64_id={player}"

headers = {
  "content-type": "application/json",
}

response = requests.get(url, headers=headers)

match_ids = [match["id"] for match in response.json()["recent_matches"]]

matchURL = f"{BASE_URL}/v2/matches/"
kills = 0

for id in match_ids:
  match_details = requests.get(matchURL + id).json()
  for i in range(10):
    try:
      if match_details["stats"][i]["steam64_id"] == player:
        kills = kills + match_details["stats"][i]["total_kills"]
    except (KeyError, IndexError) as e:
      # Handle missing keys or out-of-range indices
      continue
print(f"You have {kills} kills in the last 100 games!")
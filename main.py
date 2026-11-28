import requests

def show_data(data):
    print("Name: ", data.get("name"))
    print("Language: ", data.get("language"))
    print("Owner: ", data.get("owner").get("login"))
    print("Description: ", data.get("description"))
    print("Date Created: ", data.get("created_at"))
    print("Last Updated: ", data.get("updated_at"))
    print("Number of open pull requests: ", data.get("open_issues_count"))

url = input("Enter the URL: ")
api_url = url.replace(
    "github.com",
    "api.github.com/repos"
)
response = requests.get(api_url)

print(response.json())
if response.status_code == 200:
    show_data(response.json())
else:
    print("Failed to retrieve repository data.")
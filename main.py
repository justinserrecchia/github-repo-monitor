import requests
import time

def show_data(data):
    print("Name: ", data.get("name"))
    print("Language: ", data.get("language"))
    print("Owner: ", data.get("owner").get("login"))
    print("Description: ", data.get("description"))
    print("Date Created: ", data.get("created_at"))
    print("Last Updated: ", data.get("updated_at"))
    print("Number of open pull requests: ", data.get("open_issues_count"))
#url = input("Enter the URL: ")
#api_url = url.replace(
#    "github.com",
#    "api.github.com/repos"
#)

def active_repo(data):
    # last update was over 2 months ago
    if data.get("updated_at") < time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 60 * 60 * 24 * 60)):
        return False
    return True

def show_user_repos(data):
    for repo in data:
        print("Repository Name: ", repo.get("name"))
        print("Language: ", repo.get("language"))
        print("Owner: ", repo.get("owner").get("login"))
        print("Description: ", repo.get("description"))
        print("Active:" , "Yes" if active_repo(repo) else "No")
        print("-" * 40)

username = input("Enter username: ")
api_url = f"https://api.github.com/users/{username}/repos"
response = requests.get(api_url)
data = response.json()

#print(data)
if response.status_code == 200:
    #show_data(data)
    show_user_repos(data)
else:
    print("Failed to retrieve repository data.")
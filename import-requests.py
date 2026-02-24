import requests 

url =input("enter the url :")
r = requests.get(url)

headers = ["x-Frame-option","content-security-policy","stricyt-trensport-security"]

for h in headers:
    if h in r.headers:
        print(h,"present")
    else:
        print(h," missing (potential risk)")
        
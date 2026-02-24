import requests

domain = input("Enter the email: ").split("@")[-1].lower().strip()

url = "https://raw.githubusercontent.com/praveenjalasutram/Darkweb-Onion-Links/main/disposable_email_list.txt"

data =request.get(url).text.spitlines()

    if domain in data:
        print("Disposable email detected")
    else:
        print("Likely real email")

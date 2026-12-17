import requests
import os
import sys
if os.path.exists(".ciappo_token"):
    with open(".ciappo_token", "r") as f:
        token = f.read().strip()
else:
    token = input("Enter your token: ")
    with open(".ciappo_token", "w") as f:
        f.write(token)
# https://www.allcpp.cn/api/tk/getList.do?index=1&platform=1&size=20&type=0
if len(sys.argv) > 1:
    endpoint = sys.argv[1]
else:
    endpoint = "www.allcpp.cn"
resp = requests.get(
    f"https://{endpoint}/api/tk/getList.do",
    headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:149.0) Gecko/20100101 Firefox/149.0",
        "Cookie": f"token={token}",
        "Host": "www.allcpp.cn",
    },
    verify=False
)

for item in resp.json().get("result", {}).get("data", []):
    print(f"ID: {item['id']}, Link: https://cp.allcpp.cn/#/ticket/unpaidOrder?orderId={item['id']}")
import requests
import json

url = "http://localhost:8000/api/seed/list"
params = {
    'page': 1,
    'limit': 12,
    'sort': 'id',
    'order': 'desc'
}

print(f"请求URL: {url}")
print(f"参数: {params}")
print()

try:
    response = requests.get(url, params=params)
    print(f"状态码: {response.status_code}")
    print(f"响应头: {dict(response.headers)}")
    print()
    print("响应内容:")
    
    if response.status_code == 200:
        data = response.json()
        print(json.dumps(data, indent=2, ensure_ascii=False))
    else:
        print(response.text[:500])
        
except Exception as e:
    print(f"请求出错: {e}")

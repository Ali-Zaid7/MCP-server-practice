import request

URL = 'http://locahost:8000/mcp'
PAYLOAD = {"jsonrpc": "2.0", "method": "tools/list", "params":{}}
HEADERS = { "Accept":"application/json ,text/event-stream"}

response = request.post(URL, headers=HEADERS, json=PAYLOAD)
print(response.text)

print("="*75)

URL = 'http://localhost:8000/mcp'
PAYLOAD = {'jsonrpc': '2.0', 'id':1, 'method': 'toold/call', 'params': {"name":"get_weather", "arguements": {"city":"Karachi"}}}
HEADERS = {"Accept":"application/json, text/event-stream"}

response = request.post(URL, headers= HEADERS, json=PAYLOAD)
print(response.text)
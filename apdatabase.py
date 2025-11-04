from aruba import ArubaAPI
import json

api = ArubaAPI()
api.login()
db = api.apdatabase()
print(json.dumps(db["AP Database"], sort_keys=True, indent=1))

from aruba import ArubaAPI
import json

api = ArubaAPI()
api.login()
info = api.vapinfo()

vaps = []
for vap in info["_data"]["virtual_ap"]:
    # a, g, all or none
    mode = vap.get("vap_rf_band", {}).get("rf_band_tristate")

    band = ""
    if (mode == "a"):
        band = "5"
    elif (mode == "g"):
        band = "2.4"
    elif (mode == "all"):
        band = "2.4+5"
    sixg = vap.get("allowed_band_6ghz")
    if (sixg == {}):
        if (band == ""):
            band = "6"
        else:
            band = band + "+6"

    vap_dict = {
        "ssid": vap.get("profile-name"),
        "enabled": vap.get("vap_enable", {}).get("_present"),
        "vlan": vap.get("vlan", {}).get("vlan"),
        "band": band
    }
    vaps.append(vap_dict)

print(json.dumps(vaps))

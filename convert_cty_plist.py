import plistlib
import json

def convert_plist_to_json(plist_path, json_path):
    with open(plist_path, 'rb') as f:
        plist_data = plistlib.load(f)
    
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(plist_data, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    convert_plist_to_json('cty.plist', 'cty_dict.json')
    print("Conversion complete: cty_dict.json created.")

import requests
import json


def get_app_name():
    return "demo_addon_for_splunk_finished"


def get_data_from_api(url, helper):
    headers = {"Accept": "application/json"}

    helper.log_debug(f"Performing GET request to URL {url}")

    try:
        resp = requests.get(url=url, headers=headers)
        resp.raise_for_status()
    except Exception as e:
        helper.log_error(str(e))
        raise e

    resp_data = resp.json()

    data = resp_data.get("data")
    data = data[0]

    return data


def write_to_splunk(data, sourcetype, helper, ew):
    event = helper.new_event(json.dumps(data), sourcetype=sourcetype)
    ew.write_event(event)

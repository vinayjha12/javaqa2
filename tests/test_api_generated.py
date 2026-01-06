import pytest
import requests

# ==================== GLOBAL CONFIGURATION ====================
BASE_URL = "https://pegasus-api-qa.inseego.com"

COMMON_HEADERS = {
    "x-tenant-name": "VVDN DeviceSQA",
    "sec-ch-ua-platform": "\"Linux\"",
    "Cache-Control": "no-cache",
    "Referer": "https://pegasusqaapimanagement.developer.azure-api.net/",
    "x-application-name": "Inseego Connect",
    "x-ms-api-devportal": "templates",
    "sec-ch-ua": "\"Google Chrome\";v=\"141\", \"Not?A_Brand\";v=\"8\", \"Chromium\";v=\"141\"",
    "sec-ch-ua-mobile": "?0",
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36"
}

# ==================== TEST FUNCTIONS ====================
def test_tc_001_get_device_config_template_with_all_valid_headers():
    """
    Test ID: TC_001
    Name: Get device config template with all valid headers
    Expected: 200 OK
    """
    path = "/inseego-connect-api/template/api/device-config-template/TemplateABC_1"
    url = f"{BASE_URL}{path}"
    
    headers = {
        "x-tenant-name": "VVDN DeviceSQA",
        "sec-ch-ua-platform": "\"Linux\"",
        "Cache-Control": "no-cache",
        "Referer": "https://pegasusqaapimanagement.developer.azure-api.net/",
        "x-application-name": "Inseego Connect",
        "x-ms-api-devportal": "templates",
        "sec-ch-ua": "\"Google Chrome\";v=\"141\", \"Not?A_Brand\";v=\"8\", \"Chromium\";v=\"141\"",
        "sec-ch-ua-mobile": "?0",
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
        "subscription-Key": "b3af1e95374e4093b28ed737b5c423f0"
    }
    
    response = requests.get(url, headers=headers)
    
    assert response.status_code == 200
    
    expected_response = {
        "status": True,
        "statusCode": "TEMPLATE_FETCH_SUCCESS",
        "data": {
            "templateName": "TemplateABC_1",
            "templateDescription": "",
            "deviceModel": "FX4100",
            "deviceFw": "1.071.1.6",
            "templateConfig": {
                "DataUsageSettings": {
                    "SIM": [
                        {
                            "WarningLevel": 80,
                            "CycleStartDay": 1,
                            "SlotNumber": 1,
                            "MeteredConnection": True,
                            "MaxUsageLevel": "0 GB"
                        }
                    ]
                },
                "SIMManagementSettings": {
                    "MTUSize": 1420
                },
                "IPSecVPNSettings": {
                    "VPNTunnels": [],
                    "EnableIPSecVPN": False
                },
                "LogsSettings": {
                    "LogsEnabled": False,
                    "DebugLogEnabledSystems": "",
                    "LogsDuration": 3,
                    "DebugLogDisabledSystems": ""
                }
            },
            "dnsContentFilteringSettings": {},
            "configGroupTemplate": False
        }
    }
    
    actual_response = response.json()
    
    # Exclude dynamic date fields from comparison for test stability
    if 'data' in actual_response and actual_response['data']:
        actual_response['data'].pop('createdDate', None)
        actual_response['data'].pop('updatedDate', None)

    assert actual_response['status'] == expected_response['status']
    assert actual_response['statusCode'] == expected_response['statusCode']
    assert actual_response['data'] == expected_response['data']
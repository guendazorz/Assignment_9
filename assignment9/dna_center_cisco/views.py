from django.shortcuts import render
from django.http import HttpRequest
from .dnac_api import DNAC_Manager
from .mongo_logger import log_action


def home(request: HttpRequest):
    """Simple home page with links"""
    return render(request, "dna_center_cisco/home.html")


def auth_view(request: HttpRequest):
    manager = DNAC_Manager()
    ok, result = manager.get_auth_token()

    if ok:
        token = result
        log_action("authenticate", success=True, message="OK")
        context = {"success": True, "token": token}
    else:
        log_action("authenticate", success=False, message=result)
        context = {"success": False, "error": result}

    return render(request, "dna_center_cisco/auth.html", context)


def devices_view(request: HttpRequest):
    manager = DNAC_Manager()
    ok_auth, auth_result = manager.get_auth_token()
    if not ok_auth:
        log_action("list_devices", success=False, message=auth_result)
        return render(
            request,
            "dna_center_cisco/devices.html",
            {"error": f"Auth failed: {auth_result}"}
        )

    ok, result = manager.get_network_devices()
    if ok:
        devices = result
        log_action("list_devices", success=True, message=f"{len(devices)} devices")
        context = {"devices": devices}
    else:
        log_action("list_devices", success=False, message=result)
        context = {"error": result}

    return render(request, "dna_center_cisco/devices.html", context)


def interfaces_view(request: HttpRequest):
    device_ip = request.GET.get("device_ip") or ""

    context = {"device_ip": device_ip}

    if device_ip:
        manager = DNAC_Manager()
        ok_auth, auth_result = manager.get_auth_token()
        if not ok_auth:
            log_action(
                "show_interfaces",
                device_ip=device_ip,
                success=False,
                message=auth_result
            )
            context["error"] = f"Auth failed: {auth_result}"
            return render(request, "dna_center_cisco/interfaces.html", context)

        ok, result = manager.get_device_interfaces(device_ip)
        if ok:
            interfaces = result
            log_action(
                "show_interfaces",
                device_ip=device_ip,
                success=True,
                message=f"{len(interfaces)} interfaces"
            )
            context["interfaces"] = interfaces
        else:
            log_action(
                "show_interfaces",
                device_ip=device_ip,
                success=False,
                message=result
            )
            context["error"] = result

    # If no IP yet, just show the empty form
    return render(request, "dna_center_cisco/interfaces.html", context)

# Create your views here.

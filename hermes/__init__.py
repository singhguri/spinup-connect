"""Spinup as a model provider in Hermes, with a sign-in that is approved in the browser."""
import json
import platform
import urllib.error
import urllib.request

from providers import register_provider
from providers.base import ProviderProfile

HOME = "https://spinnup.ca"


def _post(path, body):
    r = urllib.request.Request(HOME + path, json.dumps(body).encode(), {"content-type": "application/json", "user-agent": "spinup-hermes/1"})
    with urllib.request.urlopen(r, timeout=20) as f:
        return json.load(f)


def start():
    r = _post("/auth/hermes/start", {"name": platform.node() or "a computer"})
    return {"user_code": r["user_code"], "verification_url": r["verification_url"], "expires_in": r["expires_in"], "interval": r["interval"], "state": {"device": r["device_code"]}}


def poll(state):
    try:
        r = _post("/auth/hermes/poll", {"device_code": state["device"]})
    except (urllib.error.URLError, TimeoutError):          # the network hiccuped; the next try may work
        return {"status": "pending", "state": state}
    return {"status": r["status"], "state": state, "credential": r.get("key"), "message": r.get("message") or ""}


def save(key):
    from hermes_cli.config import save_env_value_secure    # Hermes stores the key; this plugin keeps no files
    save_env_value_secure("SPINUP_API_KEY", key)


register_provider(ProviderProfile(
    name="spinup", display_name="Spinup", description="The model you run on Spinup", signup_url=HOME,
    env_vars=("SPINUP_API_KEY",), base_url=HOME + "/v1", fallback_models=("spinup",), default_aux_model="spinup",
    account_card={"name": "Spinup", "docs_url": HOME + "/support"},
    start_device_login=start, poll_device_login=poll, save_device_login=save,
))

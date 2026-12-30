from copy import deepcopy
from dataclasses import dataclass
from ipaddress import ip_interface
from pathlib import Path
import json
import re

def validate(records):
    if not isinstance(records,list): raise ValueError("Expected interface list")
    normalized, names, addresses = [], set(), set()
    for item in records:
        if not isinstance(item,dict) or set(item) != {"name","description","enabled","address"}:
            raise ValueError("Unexpected or missing interface fields")
        name, desc, enabled, address = (item[k] for k in ("name","description","enabled","address"))
        if not isinstance(name,str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9/.-]{0,63}",name):
            raise ValueError("Invalid interface name")
        if name in names: raise ValueError("Duplicate interface name")
        if not isinstance(desc,str) or len(desc)>120: raise ValueError("Invalid description")
        if type(enabled) is not bool: raise ValueError("enabled must be a boolean")
        if address is not None:
            if not isinstance(address,str) or "/" not in address: raise ValueError("Address must be IP/prefix")
            parsed = ip_interface(address)
            if parsed.ip in addresses: raise ValueError("Duplicate IP")
            addresses.add(parsed.ip)
            address = str(parsed)
        names.add(name)
        normalized.append(dict(name=name,description=desc,enabled=enabled,address=address))
    return sorted(normalized,key=lambda i:i["name"])

def plan(before, desired):
    old = {i["name"]:i for i in validate(before)}
    new = {i["name"]:i for i in validate(desired)}
    return [{"interface":n,"change":"add" if n not in old else "remove" if n not in new else "update",
             "before":old.get(n),"after":new.get(n)}
            for n in sorted(old.keys() | new.keys()) if old.get(n)!=new.get(n)]

@dataclass
class Response:
    status: int
    body: object
    etag: str | None = None

class MockAPI:
    # In-process educational simulator; not a network server.
    def __init__(self, records):
        self._state=validate(records)
        self._version=1
    def request(self, method, path, body=None, if_match=None):
        if path != "/interfaces": return Response(404,{"error":"unknown resource"})
        etag=str(self._version)
        if method=="GET": return Response(200,deepcopy(self._state),etag)
        if method!="PUT": return Response(405,{"error":"method not allowed"})
        if if_match is None: return Response(428,{"error":"conditional write required"})
        if if_match!=etag: return Response(412,{"error":"stale version"})
        try: desired=validate(body)
        except (ValueError, TypeError) as exc: return Response(400,{"error":str(exc)})
        if desired!=self._state:
            self._state=desired
            self._version+=1
        return Response(200,deepcopy(self._state),str(self._version))

def change(api, desired, approved=False, health_check=lambda state:True):
    snapshot=api.request("GET","/interfaces")
    desired=validate(desired)
    changes=plan(snapshot.body,desired)
    if not changes: return {"result":"no-change","plan":[]}
    if not approved: return {"result":"dry-run","plan":changes}
    written=api.request("PUT","/interfaces",desired,if_match=snapshot.etag)
    if written.status!=200: return {"result":"rejected","status":written.status,"plan":changes}
    observed=api.request("GET","/interfaces")
    # Read-back must match the version written, not a concurrent update.
    if observed.etag != written.etag: return {"result":"escalate-concurrent-change","plan":changes}
    try:
        healthy=observed.body==desired and bool(health_check(deepcopy(observed.body)))
    except Exception:
        healthy=False
    if healthy: return {"result":"verified","plan":changes}
    restored=api.request("PUT","/interfaces",snapshot.body,if_match=written.etag)
    return {"result":"rolled-back" if restored.status==200 else "escalate-rollback-conflict","plan":changes}

def main():
    root=Path(__file__).resolve().parents[1]
    before=json.loads((root/"fixtures/before.json").read_text())
    desired=json.loads((root/"fixtures/desired.json").read_text())
    api=MockAPI(before)
    print("DRY RUN",json.dumps(change(api,desired),indent=2))
    print("APPLY",change(api,desired,approved=True)["result"])
    print("REPEAT",change(api,desired,approved=True)["result"])
    failed=MockAPI(before)
    print("HEALTH FAILURE",change(failed,desired,approved=True,health_check=lambda s:False)["result"])
    print("RESTORED",failed.request("GET","/interfaces").body==validate(before))
if __name__=="__main__": main()

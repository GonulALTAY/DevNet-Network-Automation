import unittest
from copy import deepcopy
from src.automation import *
BEFORE=[dict(name="Gi0/1",description="old",enabled=True,address="192.0.2.1/30")]
DESIRED=[dict(name="Gi0/1",description="new",enabled=True,address="192.0.2.1/30"),
         dict(name="Gi0/2",description="Research",enabled=True,address="198.51.100.1/30")]
class AutomationTests(unittest.TestCase):
    def test_order(self): self.assertEqual(plan(DESIRED,DESIRED[::-1]),[])
    def test_changes(self): self.assertEqual([x["change"] for x in plan(BEFORE,DESIRED)],["update","add"])
    def test_remove(self): self.assertEqual(plan(DESIRED,BEFORE)[1]["change"],"remove")
    def test_invalid_bool(self):
        bad=deepcopy(BEFORE); bad[0]["enabled"]="false"
        with self.assertRaises(ValueError): validate(bad)
    def test_duplicate_name(self):
        with self.assertRaises(ValueError): validate(BEFORE+BEFORE)
    def test_duplicate_ip(self):
        bad=deepcopy(DESIRED); bad[1]["address"]=bad[0]["address"]
        with self.assertRaises(ValueError): validate(bad)
    def test_invalid_address(self):
        bad=deepcopy(BEFORE); bad[0]["address"]="300.0.0.1/24"
        with self.assertRaises(ValueError): validate(bad)
    def test_get_copy(self):
        api=MockAPI(BEFORE); result=api.request("GET","/interfaces"); result.body.clear()
        self.assertEqual(api.request("GET","/interfaces").body,BEFORE)
    def test_dry_run(self):
        api=MockAPI(BEFORE); self.assertEqual(change(api,DESIRED)["result"],"dry-run")
        self.assertEqual(api.request("GET","/interfaces").body,BEFORE)
    def test_apply_and_idempotency(self):
        api=MockAPI(BEFORE)
        self.assertEqual(change(api,DESIRED,True)["result"],"verified")
        etag=api.request("GET","/interfaces").etag
        self.assertEqual(change(api,DESIRED,True)["result"],"no-change")
        self.assertEqual(api.request("GET","/interfaces").etag,etag)
    def test_stale_version(self):
        api=MockAPI(BEFORE); snap=api.request("GET","/interfaces")
        api.request("PUT","/interfaces",DESIRED,if_match=snap.etag)
        self.assertEqual(api.request("PUT","/interfaces",BEFORE,if_match=snap.etag).status,412)
        self.assertEqual(api.request("GET","/interfaces").body,DESIRED)
    def test_api_validation(self):
        api=MockAPI(BEFORE); etag=api.request("GET","/interfaces").etag
        for path,method,body,match,code in [("/other","GET",None,None,404),("/interfaces","POST",None,None,405),("/interfaces","PUT",DESIRED,None,428),("/interfaces","PUT",{},etag,400)]:
            with self.subTest(code=code): self.assertEqual(api.request(method,path,body,match).status,code)
        self.assertEqual(api.request("GET","/interfaces").etag,etag)
    def test_rollback(self):
        api=MockAPI(BEFORE)
        self.assertEqual(change(api,DESIRED,True,lambda s:False)["result"],"rolled-back")
        self.assertEqual(api.request("GET","/interfaces").body,BEFORE)
    def test_rollback_conflict(self):
        api=MockAPI(BEFORE)
        def concurrent(s):
            snap=api.request("GET","/interfaces")
            altered=deepcopy(DESIRED); altered[0]["description"]="Other operator"
            api.request("PUT","/interfaces",altered,if_match=snap.etag)
            return False
        self.assertEqual(change(api,DESIRED,True,concurrent)["result"],"escalate-rollback-conflict")
        self.assertEqual(api.request("GET","/interfaces").body[0]["description"],"Other operator")
if __name__=="__main__": unittest.main()

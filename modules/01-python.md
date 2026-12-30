# 01 — Structured intent and Python for networking

**Time:** 3 hours. **Prerequisites:** addressing and basic Python.

CLI command sequences can be useful, but are difficult to compare and validate at scale. Structured intent represents the desired state independently of how a device realizes it. The lab uses a JSON list of interfaces: name, description, enabled, address. Python dictionaries represent records and lists represent instances. Interface IP/prefix strings are checked by ipaddress; schema checks reject duplicate names, ambiguous types and duplicate IP addresses.

## Worked change

The fictional device has Gi0/1 enabled at 192.0.2.1/30 and Gi0/2 disabled. The desired state updates the description and enables Gi0/2 with 198.51.100.1/30. A plan compares interfaces by key rather than list position. It classifies additions, removals and changed records.

Read the before and intent JSON. Run the lab. Inspect each change record and explain why raw line-by-line comparison can report false changes when interface order changes.

## Tasks

1. Reverse the order of interfaces in the intent; expected plan unchanged.
2. Change enabled to the string "false"; expected schema rejection (JSON boolean required, Python truthiness is not safe validation).
3. Create duplicate names and duplicate IP addresses; expect rejection; explain the difference between interface identity and address identity.
4. Compare IP/prefix normalization. Discuss why production validation must also detect overlapping connected subnets across relevant VRFs and validate device capabilities; this starter schema does not model VRFs.
5. Save a JSON plan, review it, then check that an identical desired state gives an empty second plan.

**Deliverable:** a machine-readable plan, documented schema decisions, and at least one negative test you wrote yourself.

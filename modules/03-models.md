# 03 — NETCONF, RESTCONF and YANG

**Time:** 3 hours.

YANG describes structured data, types, keys, configuration versus state and constraints. NETCONF is an RPC protocol that exchanges XML messages; operations such as get, get-config and edit-config have distinct semantics. Candidate datastores, locking and confirmed commit depend on server capabilities. RESTCONF provides HTTP access to data model resources, commonly with JSON or XML representations. Neither is an arbitrary CLI program over HTTP.

Inspect the original lab-interfaces.yang model: list key is name, enabled is boolean, address is a string for simplicity. A production model should use standardized address types, operational state, additional constraints and capability/schema discovery. The Python validator is intentionally stronger than this simple illustrative YANG module for IP/prefix validity.

## Exercise

1. Map the list key and leaves to the fixture records. Compare the XML get-config and edit-config example. Identify message-id, namespace, configuration target and payload.
2. Compare a RESTCONF-style resource such as /restconf/data/lab-interfaces:interfaces/interface=Gi0%2F1 with the mock's /interfaces. The mock is an abstraction, not a standards-compliant endpoint.
3. Explain why operational status differs from administrative enabled. An enabled interface can still be down.
4. Inspect vendor capabilities before selecting candidate, validate or commit operations. Avoid assuming that every server supports rollback-on-error.
5. Design a schema extension with an operational status leaf marked config false and explain why automation must not write it.

**Assessment:** translate a conceptual interface intent from JSON to XML and identify which validation is performed by model versus device capability. Do not send sample messages to real devices.

The fixture uses JSON null for an unassigned address as an internal representation. A NETCONF/RESTCONF instance of the example YANG string leaf would omit the optional leaf instead of encoding null as an address. Transform and validate at the transport boundary. The mock ETag is an illustrative version token rather than a full HTTP entity-tag implementation.

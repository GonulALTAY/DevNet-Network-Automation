# DevNet-Style Network Automation and Programmability

**Dr. Gönül Altay | Cisco Networking Academy Instructor | Computer Engineer**

An independent, practical learning repository for model-driven networking, Python, API design, configuration validation, and safe automation. The central lab treats a network change as a software-engineering problem: express intent, calculate the difference, validate input, apply a version-checked transaction, verify the outcome, and handle failure.

## Instructor background

- IT Infrastructure and Automation Development — Train-the-Trainer Course (3.02.02.02.040).
- Python — Train-the-Trainer Course (3.02.02.02.026; Cisco Networking Academy, 2020–2021 training period).
- CCNA-3 Enterprise Networking, Security & Automation — Train-the-Trainer (2021).
- Cloud-Based Digital Architecture — Train-the-Trainer (Architecting on AWS, 2020; 3.02.03.02.039).
- Computer engineering, network systems and Python-based experimental research.

DevNet-style describes the subject matter; it does not claim a DevNet professional examination credential. This is independent original educational material, not Cisco courseware.

## Course structure

| Module | Hours | Evidence of learning |
|---|---:|---|
| [01 Python and structured intent](modules/01-python.md) | 3 | Validated JSON inventory and configuration difference |
| [02 API design and HTTP](modules/02-api.md) | 3 | Request lifecycle and error-handling tests |
| [03 NETCONF, RESTCONF and YANG](modules/03-models.md) | 3 | Model tree, XML and JSON interpretation |
| [04 Automation workflows](modules/04-workflow.md) | 3 | Dry-run, version checks, rollback and CI |
| [05 Capstone](modules/05-capstone.md) | 3 | Reproducible change record and policy checks |

## Practical resources

- [Automation engine and in-process API simulator](src/automation.py)
- [Synthetic device state and desired state](fixtures/)
- [Original YANG example](models/lab-interfaces.yang)
- [NETCONF sample messages](models/)
- [Test suite](tests/test_automation.py)
- [Instructor rubric and design review](instructor/)
- [Actual execution logs](evidence/)

## Run from repository root

Python 3.10+; no credentials, dependencies, network access, physical router or external API needed.

    python -m src.automation
    python -m unittest discover -s tests -v

The API is an in-process mock using HTTP-like status codes and conditional writes; it does not open sockets or implement full RESTCONF/NETCONF. The YANG and XML examples demonstrate modelling and message structure rather than claiming interoperability with a vendor device. All devices are fictional.

## Primary references

- [Cisco developer documentation](https://developer.cisco.com/docs/)
- [Cisco Networking Academy](https://www.netacad.com/)
- [RFC 6241 NETCONF](https://www.rfc-editor.org/rfc/rfc6241)
- [RFC 7950 YANG 1.1](https://www.rfc-editor.org/rfc/rfc7950)
- [RFC 8040 RESTCONF](https://www.rfc-editor.org/rfc/rfc8040)
- [RFC 9110 HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110)
- [RFC 8259 JSON](https://www.rfc-editor.org/rfc/rfc8259)

All code, fictional data and teaching tasks are original; external specifications are linked.

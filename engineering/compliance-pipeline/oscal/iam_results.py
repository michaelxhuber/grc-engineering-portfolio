"""Render two verified Conftest runs as OSCAL 1.2.2 Assessment Results."""
from hashlib import sha256
from uuid import uuid4


CONTROLS = {"A.5.15": "ART-931BFFED", "A.8.3": "ART-A8767683"}


def uid():
    return str(uuid4())


def assessment_results(runs, policy):
    """Report each plan's own verdict, including an expected denial as a failure."""
    if len(runs) != 2:
        raise ValueError("Expected two IAM plan runs")
    plan = {"uuid": uid(), "title": "IAM plan assessment",
            "description": "Evaluate each saved Terraform plan with the same IAM policy. "
                           "This test covers planned grants only. It cannot verify live access."}
    resources = [plan]
    names = set()

    def evidence(path):
        if path.name in names:
            raise ValueError(f"Duplicate evidence name: {path.name}")
        names.add(path.name)
        digest = sha256(path.read_bytes()).hexdigest()
        link = {"href": path.name, "hashes": [{"algorithm": "SHA-256", "value": digest}]}
        resource = {"uuid": uid(), "title": path.name, "rlinks": [link]}
        resources.append(resource)
        return {"href": "#" + resource["uuid"], "description": path.name}

    rule = evidence(policy)
    results = []
    for run in runs:
        denials = run["denials"]
        if not isinstance(denials, list) or not all(isinstance(d, str) and d.strip() for d in denials):
            raise ValueError("Expected a list of denial messages")
        status = ({"state": "not-satisfied", "reason": "fail"} if denials
                  else {"state": "satisfied", "reason": "pass"})
        detail = "\n".join(denials) or "Conftest found no prohibited grants in this plan."
        observation = {
            "uuid": uid(), "description": detail, "methods": ["TEST"], "collected": run["end"],
            "relevant-evidence": [rule, evidence(run["plan"]), evidence(run["report"])],
        }
        findings = [{
            "uuid": uid(), "title": f"{cid} planned IAM grants", "description": detail,
            "props": [{"name": "control-id", "value": cid},
                      {"name": "artefact-id", "value": art}, {"name": "coverage", "value": "partial"}],
            "target": {"type": "objective-id", "target-id": art + ".iam-plan", "status": status},
            "related-observations": [{"observation-uuid": observation["uuid"]}],
        } for cid, art in CONTROLS.items()]
        selection = {"include-controls": [{"control-id": cid} for cid in CONTROLS]}
        results.append({
            "uuid": uid(), "title": run["plan"].name, "description": plan["description"],
            "start": run["start"], "end": run["end"],
            "reviewed-controls": {"control-selections": [selection]},
            "observations": [observation], "findings": findings,
        })
    return {"assessment-results": {
        "uuid": uid(), "metadata": {"title": plan["title"], "version": "1",
                                   "oscal-version": "1.2.2", "last-modified": runs[-1]["end"]},
        "import-ap": {"href": "#" + plan["uuid"]}, "results": results,
        "back-matter": {"resources": resources},
    }}

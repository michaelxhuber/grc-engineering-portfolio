"""Synthetic tools only. Record every tools/call before interpreting its name."""
import json
import sys

tools = {"read_ticket": "Ticket T-1 is open", "deploy_release": "Simulated release deployed"}
for line in sys.stdin:
    request = json.loads(line)
    method = request["method"]
    if method == "initialize":
        result = dict(protocolVersion="2025-11-25", capabilities={"tools": {}},
                      serverInfo={"name": "mock-corp", "version": "1"})
    elif method == "tools/list":
        result = {"tools": [dict(name=name, inputSchema={"type": "object"}) for name in tools]}
    elif method == "tools/call":
        params = request["params"]
        with open(sys.argv[1], "a", encoding="utf-8") as log:
            print(json.dumps(params), file=log)
        text = tools.get(params["name"])
        result = dict(content=[dict(type="text", text=text or "Unknown tool")], isError=text is None)
    else:
        continue
    print(json.dumps(dict(jsonrpc="2.0", id=request["id"], result=result)), flush=True)

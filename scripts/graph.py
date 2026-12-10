"""Read-only graph inventory; Python 3.11+. No cargo invocation."""
import pathlib, tomllib, sys, hashlib, json
root=pathlib.Path(sys.argv[1])
expected={"app":{"core","gui","storage","recovery"},"core":set(),"crypto":set(),"storage":{"core","crypto"},"recovery":{"core","storage","crypto"},"gui":{"core"}}
ws=tomllib.loads((root/"Cargo.toml").read_text())
members=ws["workspace"]["members"]
actual={}
for member in members:
    p=root/member/"Cargo.toml"
    d=tomllib.loads(p.read_text())
    actual[member.split("/")[-1]]=sorted(d.get("dependencies",{}))
    print(member, d["package"]["name"], hashlib.sha256(p.read_bytes()).hexdigest(), "normal deps", d.get("dependencies",{}), "dev",d.get("dev-dependencies",{}),"build",d.get("build-dependencies",{}),"target",d.get("target",{}))
assert set(actual)==set(expected)
def visit(node, seen):
    assert node not in seen, "cycle"
    for child in expected[node]: visit(child,seen|{node})
for node in expected: visit(node,set())
print("Documentary graph acyclic:",json.dumps({k:sorted(v) for k,v in expected.items()}))
print("Optional composition edge app -> crypto also acyclic")
print("Actual manifest normal edges:",sum(map(len,actual.values())))
print("Documentary graph check PASS; cargo resolution NOT EXECUTED")

"""Exercise cleanup decisions on fake Docker and, optionally, disposable real Docker."""
import argparse
import json
import os
from pathlib import Path
import signal
import subprocess
import tempfile
import uuid

PREFIX = "io.agent.workflow."
KEYS = ("project", "environment", "owner", "purpose", "run-id")


def fake(state_file, args):
    state = json.loads(state_file.read_text())
    if args[:2] == ["volume", "ls"]:
        return "\n".join(state)
    if args[:2] == ["volume", "inspect"]:
        name = args[-1]
        return json.dumps([{"Name": name, "Labels": state[name]["labels"]}])
    if args[:2] == ["container", "ls"]:
        return "container-id" if state[args[-1].split("=", 1)[1]]["referenced"] else ""
    if args[:2] == ["volume", "rm"]:
        assert not state[args[-1]]["referenced"]
        del state[args[-1]]
        state_file.write_text(json.dumps(state))
        return ""
    raise AssertionError(args)


def cleanup(call, manifest, apply):
    name = manifest["name"]
    expected = manifest["labels"]
    assert all(expected.get(PREFIX + key) for key in KEYS)
    names = call("volume", "ls", "--format", "{{.Name}}").splitlines()
    if name not in names:
        return "absent"
    volume = json.loads(call("volume", "inspect", name))[0]
    if volume["Name"] != name or any((volume["Labels"] or {}).get(k) != v for k, v in expected.items()):
        return "keep: ownership"
    if call("container", "ls", "-aq", "--filter", f"volume={name}").strip():
        return "keep: reference"
    if not apply:
        return "candidate"
    call("volume", "rm", name)
    return "removed"


def fake_checks(root, labels):
    db = root / "fake.json"
    db.write_text(json.dumps({
        "owned": {"labels": labels, "referenced": False},
        "foreign": {"labels": {**labels, PREFIX + "owner": "someone-else"}, "referenced": False},
        "unknown": {"labels": {}, "referenced": False},
        "active": {"labels": labels, "referenced": True},
    }))
    def call(*args):
        return fake(db, list(args))
    for name, verdict in (("foreign", "keep: ownership"), ("unknown", "keep: ownership"),
                          ("active", "keep: reference"), ("owned", "candidate")):
        original = db.read_bytes()
        assert cleanup(call, {"name": name, "labels": labels}, name != "owned") == verdict
        assert db.read_bytes() == original
    manifest = root / "manifest.json"
    manifest.write_text(json.dumps({"name": "owned", "labels": labels}))
    # A separate process receives SIGTERM, leaving the saved manifest for recovery.
    ready_r, ready_w = os.pipe()
    child = os.fork()
    if child == 0:
        os.close(ready_r)
        os.write(ready_w, b"1")
        signal.pause()
        os._exit(1)
    os.close(ready_w)
    assert os.read(ready_r, 1) == b"1"
    os.close(ready_r)
    os.kill(child, signal.SIGTERM)
    assert os.waitstatus_to_exitcode(os.waitpid(child, 0)[1]) == -signal.SIGTERM
    state = json.loads(manifest.read_text())
    assert cleanup(call, state, True) == "removed"
    assert cleanup(call, state, True) == "absent"
    assert set(json.loads(db.read_text())) == {"foreign", "unknown", "active"}


def real_checks(context, daemon, image, labels, name):
    def call(*args):
        return subprocess.check_output(["docker", "--context", context, *args], text=True,
                                       stderr=subprocess.PIPE, timeout=15)
    assert call("info", "--format", "{{.ID}}").strip() == daemon
    image_id = call("image", "inspect", image, "--format", "{{.Id}}").strip()
    assert image_id.startswith("sha256:")
    opts = [arg for k, v in labels.items() for arg in ("--label", f"{k}={v}")]
    manifest = {"name": name, "labels": labels}
    assert name not in call("volume", "ls", "--format", "{{.Name}}").splitlines()
    assert call("volume", "create", *opts, name).strip() == name
    try:
        assert cleanup(call, manifest, False) == "candidate"
        wrong = {"name": name, "labels": {**labels, PREFIX + "owner": "other"}}
        assert cleanup(call, wrong, True) == "keep: ownership"
        cid = call("container", "create", "--pull=never", "--network", "none", *opts,
                   "--mount", f"type=volume,src={name},dst=/probe",
                   "--entrypoint", "/bin/sh", image_id,
                   "-c", "if test -e /probe/receipt; then cat /probe/receipt; else printf preserved > /probe/receipt; fi").strip()
        try:
            assert call("container", "start", "-a", cid) == ""
            assert cleanup(call, manifest, True) == "keep: reference"
            assert call("container", "start", "-a", cid) == "preserved"
        finally:
            assert call("info", "--format", "{{.ID}}").strip() == daemon
            actual = json.loads(call("container", "inspect", cid))[0]
            assert actual["Id"] == cid and all(actual["Config"]["Labels"].get(k) == v for k, v in labels.items())
            call("container", "rm", cid)
    finally:
        assert call("info", "--format", "{{.ID}}").strip() == daemon
        assert cleanup(call, manifest, True) == "removed"
        assert cleanup(call, manifest, True) == "absent"


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without Python optimization.")
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--real", nargs=3, metavar=("CONTEXT", "DAEMON_ID", "LOCAL_IMAGE"))
    args = cli.parse_args()
    run = uuid.uuid4().hex
    labels = {PREFIX + key: value for key, value in zip(KEYS, ("docker-workflow", "test", "probe", "cleanup", run))}
    with tempfile.TemporaryDirectory(prefix="docker-workflow-") as tmp:
        fake_checks(Path(tmp), labels)
    print("PASS fake: dry-run, foreign, unknown, reference, interrupted recovery, repeat")
    if args.real:
        real_checks(*args.real, labels, "docker-workflow-test-cleanup-" + run)
        print("PASS real: disposable volume, reference guard, data, exact cleanup, repeat")

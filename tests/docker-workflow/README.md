# Docker workflow checks

Run `python3 tests/docker-workflow/probe.py` on POSIX. The fake checks use only a temporary directory. They check a dry run, foreign and missing labels, an active reference, recovery after an interrupted process, and repeat cleanup. The fake state records the manifest before interruption.

For an optional real probe, verify the context, daemon ID, free resources, and a pre-existing local Linux image with `/bin/sh`. Run `python3 tests/docker-workflow/probe.py --real CONTEXT DAEMON_ID LOCAL_IMAGE` only on an authorized daemon. The probe uses a new randomly named, labeled volume and one container without networking. It performs no image pull. It checks refusal while a stopped container still references the volume, verifies that the fixture can access its data, and cleans up only its recorded resources. It does not test a Docker daemon outage, real database startup, or unattended production cleanup.

The probe is a test fixture. It is not a cleanup tool for project or production resources.

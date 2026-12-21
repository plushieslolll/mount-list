# mount-list

Decode Linux mount paths and list read-only filesystems.

Read /proc/mounts on stdin. Omit --readonly to show writable mounts too. Spaces and backslashes are decoded.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 mount-list.py --readonly < example.txt
```

```text
ro iso9660 /media/Live Disk
```

Replace example.txt with your own input or pipe text to the script.

## JSON Lines

Write mount paths and read-only flags as newline-delimited JSON for use in scripts. The default text output stays unchanged.

```sh
python3 mount-list.py --jsonl --readonly < example.txt
```

First output record

```json
{"path": "/media/Live Disk", "filesystem": "iso9660", "readonly": true}
```

## Test

Run `python3 test_cli.py` to check the command line examples.

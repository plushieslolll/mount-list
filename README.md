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

## Test

Run `python3 test_cli.py` to check the command line examples.

"""A.8.6: capacity of the disks and the memory. Every number comes from the synthetic host."""
import json
import unittest
from unittest.mock import patch

import collect
from synthetic_host import BLOCK, SyntheticHost, disk


class CapacityTests(unittest.TestCase):
    def setUp(self):
        self.host = SyntheticHost()
        self.host.__enter__()
        self.addCleanup(self.host.__exit__)
        self.history = self.host.dir / "state" / "capacity-history.json"

    def check(self, expected, *parts):
        with patch.object(collect, "CONTROLS", [c for c in collect.CONTROLS if c[0] == "A.8.6"]):
            row, = collect.collect()["controls"]
        self.assertEqual(expected, row["status"], row["detail"])
        for part in parts:
            self.assertIn(part, row["detail"])
        return row["detail"]

    def mounts(self, *lines):
        self.host.write("mounts", "".join(f"{line} rw 0 0\n" for line in ("/dev/vda1 / ext4", *lines)))

    def test_healthy_host_passes(self):
        # 1 block a day: 1000 - 610 - 50 reserved blocks are free on the fuller disk.
        detail = self.check("pass", "2 disk file systems, at most 64% of space and 9% of inodes", "full in 340 days",
                            "65% of memory")
        self.assertNotIn("no forecast", detail)

    def test_each_limit_fails_on_its_own(self):
        for label, disks, memory, expected in (
            ("space", {"/srv": disk(used=82)}, None, "ABOVE THE LIMIT: /srv;"),
            ("inodes", {"/": disk(used=10, inodes=86)}, None, "ABOVE THE LIMIT: /;"),
            ("memory", {}, "MemTotal: 1000 kB\nMemFree: 900 kB\nMemAvailable: 99 kB\n", "TOO LOW"),
        ):
            with self.subTest(limit=label), SyntheticHost() as self.host:
                self.host.usage({})
                self.host.disks.update(disks)
                if memory:
                    self.host.write("meminfo", memory)
                self.check("fail", expected)

    def test_a_value_at_the_limit_passes(self):
        self.host.usage({})
        self.host.disks["/"] = disk(used=10, inodes=85)
        self.host.write("meminfo", "MemTotal: 1000 kB\nMemAvailable: 100 kB\n")
        self.assertNotIn("TOO", self.check("pass", "85% of inodes", "10% of memory"))

    def test_space_reserved_for_root_is_not_free(self):
        self.host.usage({})
        self.host.disks["/"] = disk(used=81)  # 81 of the 95% that other users can fill
        self.check("fail", "85% of space")

    def test_fast_growth_fails_before_the_disk_is_full(self):
        self.host.usage({"/srv": [610 - 12 * (20 - n) for n in range(20)]})  # 340 free blocks, 12 more each day
        self.check("fail", "full in 28 days", "TOO SOON: /srv;")
        self.host.usage({"/srv": [610 - 11 * (20 - n) for n in range(20)]})
        self.check("pass", "full in 31 days")

    def test_a_shrinking_or_constant_disk_has_no_end_date(self):
        self.host.usage({"/": [700 - n for n in range(20)], "/srv": [610] * 20})
        self.check("pass", "no growth;")

    def test_a_short_history_gives_no_forecast_and_says_so(self):
        self.host.usage({"/": [420] * 20, "/srv": [100 + n for n in range(13)]})  # would be full at once
        self.check("pass", "no forecast yet for 1, needs 14 days")
        days = {"used_bytes": {"/srv": {"2026-01-01": 0, "2026-01-02": 0}}}  # long enough, but only three values
        self.host.write("state/capacity-history.json", json.dumps(days))
        self.check("pass", "no forecast yet for 2")

    def test_the_shortest_history_with_a_forecast(self):
        days = dict.fromkeys(("2026-01-01", "2026-01-03", "2026-01-05", "2026-01-07", "2026-01-09", "2026-01-11"), 0)
        self.host.write("state/capacity-history.json", json.dumps({"used_bytes": {"/srv": days}}))
        self.check("fail", "TOO SOON: /srv", "no forecast yet for 1")  # 7 values over 14 days with today

    def test_the_history_grows_by_one_value_a_day_and_forgets_old_ones(self):
        self.history.unlink()
        self.check("pass", "no forecast yet for 2")
        self.check("pass")
        self.assertEqual({"/": {"2026-01-15": 420 * BLOCK}, "/srv": {"2026-01-15": 610 * BLOCK}},
                         json.loads(self.history.read_text())["used_bytes"])
        self.host.usage({"/": [1] * 60})
        self.check("pass")
        self.assertEqual(31, len(json.loads(self.history.read_text())["used_bytes"]["/"]))

    def test_check_mode_writes_no_history(self):
        self.history.unlink()
        with patch.object(collect, "SAVE_STATE", False):
            self.check("pass")
        self.assertFalse(self.history.exists())

    def test_a_damaged_history_is_an_error(self):
        for text in ("", "[]", "{}", '{"used_bytes": {"/": {"yesterday": 1}}}', '{"used_bytes": {"/": {"2026-01-14": "1"}}}',
                     '{"used_bytes": {"/": {"2026-01-14": -1}}}', '{"used_bytes": {"/": {"2026-01-14": NaN}}}'):
            with self.subTest(text=text):
                self.host.write("state/capacity-history.json", text)
                self.check("fail", "collection failed")

    def test_values_from_the_future_are_ignored(self):
        self.host.write("state/capacity-history.json", json.dumps({"used_bytes": {"/srv": {
            f"2026-02-{day:02d}": 0 for day in range(1, 28)}}}))
        self.check("pass", "no forecast yet for 2")

    def test_every_disk_is_found_once(self):
        self.mounts("/dev/vda1 /var/bind ext4", "/dev/vdb1 /srv/long/path ext4", "/dev/vdb1 /srv ext4",
                    r"/dev/vdc1 /data\040disk xfs", "pool/home /home zfs", "tmpfs /run tmpfs", "/dev/loop1 /snap/a squashfs",
                    "/dev/fuse /run/doc fuse", "overlay /var/lib/box overlay")
        self.assertEqual(["/", "/data disk", "/home", "/srv"], collect.file_systems())

    def test_a_root_file_system_without_a_device_counts(self):
        self.host.write("mounts", "overlay / overlay rw 0 0\n/dev/vdb1 /srv ext4 rw 0 0\n")
        self.assertEqual(["/", "/srv"], collect.file_systems())

    def test_a_disk_that_the_collector_cannot_reach_is_an_error(self):
        self.mounts("/dev/vdb1 /srv ext4", "tmpfs /srv tmpfs")  # covered, for example by a systemd sandbox
        self.check("fail", "collection failed: RuntimeError")
        self.mounts("/dev/vdb1 /elsewhere ext4")  # statvfs() doesn't find it
        self.check("fail", "collection failed: KeyError")

    def test_incomplete_system_files_are_errors(self):
        for name, text in (("mounts", ""), ("mounts", "/dev/vdb1 /srv ext4 rw 0 0\n"), ("mounts", "/dev/vda1 / ext4\n"),
                           ("meminfo", ""), ("meminfo", "MemTotal: 1000 kB\n"), ("meminfo", "MemTotal: 0 kB\nMemAvailable: 0 kB\n")):
            with self.subTest(file=name, text=text), SyntheticHost() as self.host:
                self.host.write(name, text)
                self.check("fail", "collection failed")

    def test_a_file_system_without_a_size_is_an_error(self):
        self.host.disks["/srv"] = disk(used=0, total=0)
        self.check("fail", "collection failed: RuntimeError")

    def test_a_file_system_without_inode_limit_is_judged_by_its_space(self):
        self.host.disks["/srv"].f_files = self.host.disks["/srv"].f_ffree = 0
        self.check("pass", "9% of inodes")

    def test_a_limit_that_switches_the_check_off_is_refused(self):
        for setting, values in (("CAPACITY_MAX_USED", (0, 100, float("nan"))), ("CAPACITY_MIN_MEMORY", (0, 100, float("nan"))),
                                ("CAPACITY_MIN_DAYS", (0, float("inf"), float("nan")))):
            for value in values:
                with self.subTest(setting=setting, value=value), patch.object(collect, setting, value):
                    self.check("fail", "out of range")


if __name__ == "__main__":
    unittest.main()

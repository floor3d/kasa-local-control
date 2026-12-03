python kasa_child.py --host 192.168.0.28 --child 2          # toggle
python kasa_child.py --host 192.168.0.28 --child 2 --on     # force on
python kasa_child.py --host 192.168.0.28 --child 2 --off    # force off

```
0 */3 * * * /path/to/kasa-local-control/.venv/bin/python /path/to/kasa-local-control/toggle_child.py --host 192.168.4.230 --child 2 --off >> /path/to/kasa-local-control/cron.log 2>&1
30 2-23/3 * * * /path/to/kasa-local-control/.venv/bin/python /path/to/kasa-local-control/toggle_child.py --host 192.168.4.230 --child 2 --on >> /path/to/kasa-local-control/cron.log 2>&1
```

# Running on a schedule

```
*/30 * * * * cd /opt/qr-code-gen && .venv/bin/python app.py >> logs/run.log 2>&1
```

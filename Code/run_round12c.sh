#!/usr/bin/env bash
# Chờ run_round12b.sh xong, rồi dựng lại các bảng từ JSON mới.
# Chạy: setsid nohup bash run_round12c.sh > ../Result/logs/round12c.log 2>&1 < /dev/null &
cd "$(dirname "$0")"
until grep -q "ROUND12B DONE" ../Result/logs/round12b.log 2>/dev/null; do sleep 300; done
python3 ../Tables/build_tables.py
echo "ROUND12C DONE $(date)"

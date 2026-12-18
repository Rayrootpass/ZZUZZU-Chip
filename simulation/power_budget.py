#!/usr/bin/env python3
"""Illustrative equal-split optical power budget; NOT a photonic-compute benchmark."""
import argparse
import csv
import math
from pathlib import Path

DEFAULT_PATHS = (16, 256, 4096, 65536, 1000000)

def path_power_uw(input_w, n_paths, stages, loss_db):
    if input_w < 0 or n_paths < 1 or stages < 0 or loss_db < 0:
        raise ValueError('invalid physical/model parameters')
    return input_w * 1e6 * 10 ** (-stages * loss_db / 10) / n_paths

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input-w', type=float, default=1.0)
    p.add_argument('--stages', type=int, default=10)
    p.add_argument('--loss-db', type=float, default=0.2, help='per-stage insertion loss in dB')
    p.add_argument('--threshold-uw', type=float, default=1.0, help='illustrative per-path threshold')
    p.add_argument('--output', default='results/power_budget.csv')
    a = p.parse_args()
    if not math.isfinite(a.input_w) or not math.isfinite(a.loss_db) or not math.isfinite(a.threshold_uw) or a.threshold_uw < 0:
        p.error('input, loss and threshold must be finite nonnegative numbers')
    rows=[]
    for n in DEFAULT_PATHS:
        power=path_power_uw(a.input_w,n,a.stages,a.loss_db)
        rows.append({'paths':n,'power_per_path_uw':f'{power:.9f}', 'above_assumed_threshold':str(power>=a.threshold_uw)})
    dest=Path(a.output); dest.parent.mkdir(parents=True,exist_ok=True)
    with dest.open('w',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys());writer.writeheader();writer.writerows(rows)
    for row in rows: print(row)
    print(f'Wrote {dest}; no numerical-accuracy or hardware claims implied.')

if __name__=='__main__': main()

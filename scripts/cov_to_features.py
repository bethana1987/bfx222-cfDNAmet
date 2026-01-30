#!/usr/bin/env python3
import argparse, gzip, math

def main():
    ap = argparse.ArgumentParser(description="Convert Bismark .cov.gz to CpG feature table (beta, M-value, coverage).")
    ap.add_argument("--cov", required=True, help="Input Bismark coverage file (*.bismark.cov.gz)")
    ap.add_argument("--mincov", type=int, default=5, help="Minimum CpG coverage")
    ap.add_argument("--out", required=True, help="Output TSV (optionally .gz)")
    args = ap.parse_args()

    eps = 1e-6
    out_is_gz = args.out.endswith(".gz")

    opener_out = gzip.open if out_is_gz else open
    with gzip.open(args.cov, "rt") as f, opener_out(args.out, "wt") as o:
        o.write("chr\tpos\tbeta\tcoverage\tM_value\n")
        for line in f:
            chrom, start, end, pct, meth, unmeth = line.strip().split()
            meth = int(meth); unmeth = int(unmeth)
            cov = meth + unmeth
            if cov < args.mincov:
                continue
            beta = float(pct) / 100.0
            mval = math.log2((beta + eps) / (1 - beta + eps))
            o.write(f"{chrom}\t{start}\t{beta:.6f}\t{cov}\t{mval:.6f}\n")

if __name__ == "__main__":
    main()

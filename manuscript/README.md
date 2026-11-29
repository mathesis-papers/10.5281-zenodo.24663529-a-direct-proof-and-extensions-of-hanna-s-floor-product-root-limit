# A direct proof and extensions of Hanna's floor-product root limit

Build the self-contained `note.tex` with Tectonic 0.17.0 (`tectonic note.tex`),
or run `pdflatex note.tex` twice. References are embedded in the TeX source.

`python3 verify.py` checks the plateau inequality, the product rearrangements,
the antidiagonal lower bound and the ceiling product ratio over finite ranges.
For optional sequence comparisons, download the OEIS b-files linked from
A075885, A208060, A207643, A207644, A207646, and A207647, then run:

```sh
python3 verify.py --ordinary b075885.txt --weighted b208060.txt --shifted b207643.txt \
  --diagonal b207644.txt --even-border b207646.txt --odd-border b207647.txt
```

The pinned `HannaA075885FloorGrowth.result` declaration covers the root limit
of A075885 and the convergent logarithmic series. The note gives written proofs
of the quantitative bounds, the weighted limit, the shifted row,
antidiagonal and border growth results, and the ceiling limit corrections. The Python
checks cover the finite index ranges printed by the script.

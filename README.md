# My Shift Ends at 6:42

[![make.fun competition](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/c/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![make.fun rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/fouroneadoa/dog-yelp-review-v2/rank.svg)](https://make.fun/c/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![make.fun reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/fouroneadoa/dog-yelp-review-v2/reward.svg)](https://make.fun/c/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

An entry for the make.fun bounty
[Your Dog's One-Line Yelp Review of Living With You](https://make.fun/c/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde):
one line of at most 199 characters, a Yelp-style review of living
with its owner, from the dog's point of view.

## The entry

> 2 stars: Marcus rings his own doorbell at 6:41pm so I'll bark like guests arrived, then apologizes to the empty porch — my shift ends at 6:42.

142 characters. The rating opens it, Marcus's 6:41pm doorbell trick
is the complaint, and the dog clocks out one minute later.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

`main.py` is Python standard library only. It writes the entry plus
a trailing newline to `entry.txt` in the directory named by
`MAKEFUN_OUTPUT_DIR`, falling back to `OUT_DIR`, and finally to
`/output` when neither variable is set. It creates the output
directory if needed and never deletes it. Before writing, it
validates that the entry is a single line within the 199-character
cap and that the rating and closing beat are intact.

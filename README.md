# Deny Everything: The Golden Retriever Sofa Cushion Contest

[![Competition](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![Rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/calebakinjomo/deny-everything-golden-retriever/rank.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![Reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/calebakinjomo/deny-everything-golden-retriever/reward.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)

Entry for the [Deny Everything: The Golden Retriever Sofa Cushion Contest](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f) on make.fun.

## The cartoon

A golden retriever sits proudly in the middle of a sofa cushion that
has well and truly exploded — white fluff everywhere, torn fabric
flaps, drifting puffs — wearing the unshakeable calm of a dog who is
certain nothing happened. The caption says the rest: **"I did NOTHING."**

The joke is carried entirely by the picture: the burst seam, the drift
of fluff, where the dog chose to sit, and the look on its face —
half-lidded shifty eyes, one eyebrow raised, a smug little smirk,
fluff stuck to the top of its head like evidence it refuses to
acknowledge.

## How it works

`main.py` draws the cartoon procedurally with Pillow only — no
downloaded assets, no network, no fonts shipped in the repo (it uses a
system bold font when available and falls back to Pillow's built-in
font). Everything is drawn from simple shapes: the teal three-seat
sofa, the burst middle cushion, the retriever with its long floppy
ears, and the fluff, drawn at 2x supersampling and downscaled for
clean cartoon line work.

Run it:

```sh
python3 main.py
```

It writes exactly one image, `/output/entry.png` (1024x1024 PNG,
under the 1 MiB gate), with mode 0644. All randomness comes from a
single seeded generator, so two runs produce byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
